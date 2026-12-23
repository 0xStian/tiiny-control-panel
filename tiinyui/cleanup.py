"""Disk clean-up on your Tiiny: what can go, and removing it. TiinyOS has this since service 0.1.64.

The Tiiny decides what is left over (broken downloads, files from finished installations, agents' files nothing uses any
more, old update files); installed models, agents and your data aren't touched. Tiiny doesn't document these requests
(core service, with the API key, and the Tiiny's own id in X-Device-Id so that a request can't hit another one):
  GET  /api/v1/sys/storage/cleanup/capabilities     is it available
  POST /api/v1/sys/storage/cleanup/scans            look for things that can go: a scan, good for a few minutes
  GET  /api/v1/sys/storage/cleanup/scans/ID         how far it is, and what it found, by kind
  POST /api/v1/sys/storage/cleanup/jobs             {"request_id", "scan_id", "categories"}: remove these kinds
  GET  /api/v1/sys/storage/cleanup/jobs/REQUEST_ID  how far that is, and how much it freed
A scan can be used once. The panel remembers the last scan and the last clean-up, so you can leave the page meanwhile.
"""

from __future__ import annotations

import re
import threading
import uuid

from . import device, firmware
from .common import BadRequest, DeviceError, error_message

BASE = "/api/v1/sys/storage/cleanup"
SINCE = "0.1.64"
SCANNED = ("ready", "partial", "failed")        # a scan that's over; every other state means it's still looking
CLEANED = ("succeeded", "partial", "failed")    # ...and a clean-up
REASONS = {   # the Tiiny's codes, for people
    "SCAN_EXPIRED": "The list is too old. Look again, then clean up.",
    "SCAN_NOT_FOUND": "The list is too old. Look again, then clean up.",
    "SCAN_ALREADY_USED": "This list was used already. Look again to see what's left.",
    "SCAN_BUSY": "Your Tiiny is looking already. Try again in a moment.",
    "CLEANUP_IN_PROGRESS": "Your Tiiny is cleaning up already. Wait until that's done.",
    "CLEANUP_DISABLED": "Your Tiiny says disk clean-up isn't available on it.",
    "STORAGE_NOT_READY": "Your Tiiny's disk isn't ready. After a restart, log in first.",
    "DEVICE_ACCOUNT_REQUIRED": "Your Tiiny only lets its own account do this. Log in again under Account.",
}

_LOCK = threading.Lock()
_LAST = {"address": "", "scan": "", "job": ""}


class Refused(BadRequest):
    """The Tiiny said no; `code` is its reason."""

    def __init__(self, code, message):
        super().__init__(REASONS.get(code) or message)
        self.code = code


def _device_id(info) -> str:
    r = device.device_json(info, "discovery", "GET", "/device.json", timeout=5)
    did = (r["json"].get("device_id") if isinstance(r.get("json"), dict) else "") or info.get("id")   # (that port may be closed on the way here)
    if not did:
        raise DeviceError(r.get("error") or "Your Tiiny didn't say which one it is.")
    return str(did)


def _call(info, method, path, body=None, timeout=20):
    status, data, text = device.call(info, "core", method, BASE + path, body=body, timeout=timeout,
                                     headers={"X-Device-Id": _device_id(info)})
    if status == 404 and not isinstance(data, dict):
        return None   # an older TiinyOS: the web server doesn't know the address at all
    if not 200 <= status < 300 or not isinstance(data, dict):
        d = data if isinstance(data, dict) else {}
        inner = d.get("error") if isinstance(d.get("error"), dict) else d.get("detail") if isinstance(d.get("detail"), dict) else d
        raise Refused(str(inner.get("code") or ""), str(inner.get("message") or "") or error_message(data, text, status))
    return data


def _int(v) -> int:
    return int(v) if isinstance(v, (int, float)) and not isinstance(v, bool) and v > 0 else 0


def _dict(v) -> dict:
    return v if isinstance(v, dict) else {}


def _scan_view(d) -> dict:
    state = str(d.get("state") or "").lower()
    kinds = [{"kind": str(c.get("category") or ""), "count": _int(c.get("candidate_count")), "bytes": _int(c.get("estimated_bytes")),
              "missing": str(c.get("state") or "") == "unavailable"}
             for c in d.get("categories") or [] if isinstance(c, dict) and c.get("category")]
    return {"id": str(d.get("scan_id") or ""), "done": state in SCANNED, "state": state, "kinds": kinds,
            "bytes": _int(d.get("estimated_bytes")), "percent": min(100, _int(_dict(d.get("progress")).get("percent"))),
            "expires_at": str(d.get("expires_at") or "")}


def _job_view(d) -> dict:
    state, p = str(d.get("state") or "").lower(), _dict(d.get("progress"))
    freed = d.get("freed_bytes")
    return {"id": str(d.get("request_id") or ""), "done": state in CLEANED, "state": state,
            "percent": min(100, _int(p.get("percent"))), "handled": _int(p.get("processed_count")), "total": _int(p.get("total_count")),
            "kinds": [str(k) for k in d.get("categories") or [] if isinstance(k, str)],
            "removed": _int(d.get("removed_count")), "skipped": _int(d.get("skipped_count")), "failed": _int(d.get("failed_count")),
            "freed": _int(freed) if isinstance(freed, (int, float)) else None,
            "reasons": [str(r) for r in d.get("reason_codes") or [] if isinstance(r, str)][:6]}


def _remember(info, **what):
    with _LOCK:
        if _LAST["address"] != info["usual"]:
            _LAST.update(address=info["usual"], scan="", job="")
        _LAST.update(what)


def _last(info) -> dict:
    with _LOCK:
        return dict(_LAST) if _LAST["address"] == info["usual"] else {"scan": "", "job": ""}


def _found(info, path, view):
    """A scan or a clean-up by its id; None when the Tiiny doesn't have it any more."""
    try:
        d = _call(info, "GET", path)
    except Refused as e:
        if e.code in ("SCAN_NOT_FOUND", "SCAN_EXPIRED", "JOB_NOT_FOUND"):
            return None
        raise
    return view(d) if d else None


def overview(info) -> dict:
    """What the card shows: can this Tiiny do it, and the last scan and clean-up of this run of the panel."""
    try:
        can = _call(info, "GET", "/capabilities")
    except Refused as e:
        if e.code == "CLEANUP_DISABLED":
            return {"supported": True, "enabled": False, "why": str(e)}
        raise
    if can is None:
        return {"supported": False, "version": firmware.current_version(info), "needs": SINCE}
    out = {"supported": True, "enabled": can.get("enabled") is not False, "scan": None, "job": None}
    if not out["enabled"]:
        return dict(out, why=REASONS["CLEANUP_DISABLED"])
    last = _last(info)
    if last["job"]:
        out["job"] = _found(info, f"/jobs/{last['job']}", _job_view)
    if last["scan"]:
        out["scan"] = _found(info, f"/scans/{last['scan']}", _scan_view)
    return out


def scan(info) -> dict:
    """Start looking. Nothing is removed."""
    d = _call(info, "POST", "/scans", {})
    if d is None:
        raise BadRequest(f"Your Tiiny can't do this yet: it comes with TiinyOS service {SINCE}.")
    view = _scan_view(d)
    if not re.fullmatch(r"[\w.:-]{1,80}", view["id"]):
        raise DeviceError("Your Tiiny didn't start looking.")
    _remember(info, scan=view["id"], job="")
    return view


def start(info, scan_id, kinds) -> dict:
    """Remove what the scan found, of these kinds."""
    last = _last(info)
    if not scan_id or scan_id != last["scan"]:
        raise BadRequest(REASONS["SCAN_NOT_FOUND"])
    if not isinstance(kinds, list) or not kinds or not all(isinstance(k, str) and re.fullmatch(r"[a-z_]{3,60}", k) for k in kinds):
        raise BadRequest("Choose what to remove.")
    rid = str(uuid.uuid4())
    d = _call(info, "POST", "/jobs", {"request_id": rid, "scan_id": scan_id, "categories": sorted(set(kinds))}, timeout=30)
    if d is None:
        raise BadRequest(f"Your Tiiny can't do this yet: it comes with TiinyOS service {SINCE}.")
    _remember(info, scan="", job=rid)
    device._STORAGE.pop(info["address"], None)   # the disk gauge asks again
    return _job_view(dict(d, request_id=d.get("request_id") or rid))
