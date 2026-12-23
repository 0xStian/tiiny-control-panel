# Changelog

All notable changes to this project are listed here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow [Semantic Versioning](https://semver.org/).

## [Unreleased]

## [1.7.1] - 2026-12-23

Two kinds of version numbers appear below: **1.7.1** is this panel, and **TiinyOS service 0.1.x** is the software on your Tiiny itself (**System → Firmware** shows yours).

### Fixed

- **Disk clean-up** (**System**) works on a Tiiny with TiinyOS service 0.1.64. In panel 1.6.0 and 1.7.0 it only said "The request targets another device": a Tiiny has two ids, and the panel used the one the clean-up doesn't go by. It also asked for the list of leftovers in a form the Tiiny refuses. Nothing was removed, and nothing is wrong with a Tiiny that showed this message.
- **Looking for leftovers in a second window** while a clean-up is running no longer makes the panel lose sight of that clean-up.

The clean-up was checked with the program TiinyOS service 0.1.64 itself uses for it, running on a PC, but not on a real Tiiny with that version yet.

## [1.7.0] - 2026-12-23

Two kinds of version numbers appear below: **1.7.0** is this panel, and **TiinyOS service 0.1.x** is the software on your Tiiny itself (**System → Firmware** shows yours).

### Added

- **Convert a model** (**Models → Convert a model**). Paste the link of a model on Hugging Face, or say what you're looking for ("norwegian speech"), and the panel finds the easiest way to get it onto your Tiiny: from Tiiny's store, converted by the Tiiny itself, or converted on your computer with [Tiiny's own converter](https://github.com/Tiiny-AI/tiiny-export). It says beforehand whether that works, how much of your Tiiny's memory the model takes, what your computer needs and how long it takes. The guide shows it step by step: [Convert a model](https://github.com/0xStian/tiiny-control-panel/blob/main/docs/USER_GUIDE.md#convert-a-model).
  - **Nothing to install:** the panel sets up the converter the first time, in its own folder, and one button removes it.
  - **It goes on when you close the page,** picks up where it stopped after an interruption, and tells you when it's done.
  - **Chat, pictures and speech recognition:** kinds of models that were converted and tried on a real Tiiny, among them small ones that answer questions about photos, receipts and screenshots.
  - **Agent mode and tools** work with them too, if the model's makers taught it to use tools. The panel says so beforehand.
  - **Ordinary computers will do.** The panel's copy of the converter needs about half the memory of the original.
  - **Converting needs Linux** from 2024 or newer (glibc 2.39), and doesn't work on a Mac yet. Other computers can still use the store, your Tiiny's own import, and finished model files.
  - **Not yet:** mixtures of experts, such as the "35B-A3B" models. The panel says so, and names ready-made ones from Tiiny's store.
- **Model files.** Keep a converted model as one file, and add such a file to any Tiiny. The panel shows what a file says about itself and warns you before anything is added.

### Changed

- **Import from Hugging Face** is part of **Convert a model** now. When your Tiiny can convert a model itself, the panel says so and lets it.
- **Tabs work with the arrow keys** everywhere in the panel, and the keyboard stays on the tab you chose.
- **Apps that speak Ollama's API** are told which models can use tools. Some of them only offer their agent mode with models that say so.

### Fixed

- **The status at the bottom left** says your Tiiny's name again. On TiinyOS service 0.1.56 and later it only said "Connected".
- **A full disk** on the panel's computer is said in plain words. It used to be an "Internal error".
- **When your Tiiny can't be reached,** the panel says so after 20 seconds at the latest. Some requests used to wait for over two minutes.

### Security

- **A device with limited access could see and stop some jobs that are meant for full access only:** a backup or an update of the panel, or a command that agent mode was running. It couldn't start any. The page never offered this, but someone with such a device could have asked the panel for it. This affects panel 1.6.0 and earlier; panel 1.7.0 fixes it. (Limited devices still see your chats, with what agent mode did there, and can stop a reply.)

## [1.6.0] - 2026-12-23

Two kinds of version numbers appear below: **1.6.0** is this panel, and **TiinyOS service 0.1.x** is the software on your Tiiny itself (**System → Firmware** shows yours).

### Added

- **Your Tiiny away from home, with Tailscale** (**Network → Tailscale**, for a Tiiny with TiinyOS service 0.1.62 or later). Sign your Tiiny in with a link to Tailscale's own page, switch remote access on or off, and copy its addresses for apps that speak the OpenAI, Anthropic or Ollama API. The card also says what's missing: internet access for the Tiiny, a newer TiinyOS, or Tailscale on this computer.
- **The panel follows your Tiiny.** When it doesn't answer at its usual address, the panel reaches it over Tailscale, and goes back by itself. Chats, Studio, routines and your apps on Integrations come along. The status and the dashboard say when you're connected over Tailscale, and a switch turns it off. Before it uses an address, the panel makes sure, without the key, that your own Tiiny answers there. See the guide's new chapter, [Your Tiiny away from home](https://github.com/0xStian/tiiny-control-panel/blob/main/docs/USER_GUIDE.md#your-tiiny-away-from-home).
- **Disk clean-up** (**System**, for a Tiiny with TiinyOS service 0.1.64 or later). See what's left over on your Tiiny's disk, by kind and size, and remove what you tick: broken downloads, and leftovers from models, agents and updates.

### Changed

- **Safer TiinyOS updates.** The Firmware card shows Tiiny's own warning before and during an update: keep the power on, and wait at least 5 minutes if something seems stuck. For a Tiiny with TiinyOS service 0.1.60 or older it leads to Tiiny's guide instead of offering **Install**, because Tiiny updates those versions with a script.
- **Restarting, shutting down and updating** warn you while you're connected over Tailscale: your Tiiny locks itself, and you might only be able to log in at home.

### Fixed

- **The Account page** said no e-mail address was bound when it couldn't ask. It now leaves the line out.
- **System → Panel settings** showed the letter "e" as the example for the device address.
- **Tick boxes on a phone** became smaller beside a long text.

### Security

**Panel 1.6.0 fixes both flaws below. Panel 1.5.1 and older have them, so please update.**

- **A device with limited access could get your Tiiny's API key.** Older panels passed on what the Tiiny answered as it was, and a Tiiny with TiinyOS service 0.1.60 puts the key into one of its answers. The panel now takes the key out of everything it passes on or saves, whatever version your Tiiny has.
- **A device with limited access could send requests to your Tiiny's account service**, with your key attached. The page never did, but someone with such a device could have tried to change your account's settings that way. The panel now refuses them.

If you paired a phone or tablet you don't trust, remove it under **System**.

### Good to know

- **Tried on a Tiiny with TiinyOS service 0.1.62:** signing in to Tailscale and signing out again.
- **Not tried on a real Tiiny yet:** switching remote access off and on, reaching it from outside the home, and the disk clean-up, which needs TiinyOS service 0.1.64. They were checked against a stand-in that answers like a Tiiny. If something looks odd, please [open an issue](https://github.com/0xStian/tiiny-control-panel/issues).

## [1.5.1] - 2026-12-02

### Fixed

- **The panel on a Tiiny updated to TiinyOS 1.1 (Service 0.1.56 and later)** ([#11](https://github.com/0xStian/tiiny-control-panel/issues/11)). The update took away an
  answer the panel relied on in three places. Tried on a Tiiny with Service 0.1.60.
  - **Resources on the Dashboard** said "404 page not found". It shows NPU, CPU, RAM and disk again. On an updated
    Tiiny, RAM is a percentage only: the device no longer says it in bytes.
  - **Code review and Routines** took an updated Tiiny for switched off. A review stopped with "Your Tiiny stopped
    answering" as soon as one step took longer than a minute, and a routine was put off and then skipped. Both now
    ask a part of the device that every version has.
  - **Restart device and Shut down** go through your Tiiny's update service, which is where newer versions do it.
    A device without that service is asked the way it was before.
  - **Good to know:** the address in Tiiny's update notes, `http://127.0.0.1:60000`, belongs to the TiinyOS app on a
    Mac or a Windows PC. The panel doesn't use it, and apps you connected through Integrations keep their address.
- **Signing in to a panel started with `--host`** ([#8](https://github.com/0xStian/tiiny-control-panel/issues/8)). The sign-in link the panel printed for that address
  was always refused, and the page said "Lost contact with the panel". The link works now. For a machine that is
  always on, `--server` is still the better way: every device signs in with its own link, with full or limited
  access.

### Added

- **The Speed card also counts your apps on Integrations** ([#10](https://github.com/0xStian/tiiny-control-panel/issues/10)). A reply the panel passes on for an app
  is timed like a chat's own: tokens per second, and the wait for the first piece. An app that talks to your Tiiny
  directly can't be timed: the device counts its tokens, not its time.
- **A thinking box you close stays closed** ([#9](https://github.com/0xStian/tiiny-control-panel/issues/9)). Close the box while a model is thinking, and later
  replies think with it closed, showing only "Thinking…". Open one while it thinks and they show their thoughts
  again. The panel remembers this per browser.

### Changed

- **Keyboard and screen readers** ([#12](https://github.com/0xStian/tiiny-control-panel/issues/12)).
  - **The Dashboard keeps the keyboard focus.** Its cards were redrawn every four seconds, and a focused button
    (*Unload*, *Stop*, a part of the NPU bar) was thrown away with them. A card is now only replaced when it shows
    something new, and the focus then goes back to the same button of the same model. The Models list does the same
    while a model loads or downloads and when you choose a filter.
  - **Small grey text is darker** (times, sizes, model IDs): at least 4.5:1 against every background, in the light
    and the dark theme.
  - **The parts of the NPU bar** show a focus ring and say their model and its share.
  - **Gauges and progress bars** tell a screen reader what they show and how far they are, and buttons that are
    only an icon have a name.

## [1.5.0] - 2026-11-23

### Added

- **Token usage on the Dashboard** ([#2](https://github.com/0xStian/tiiny-control-panel/issues/2)). How much text your
  models read (prompts) and wrote (answers), for today, 7 days, 4 weeks or all time: the totals, a bar per day, and
  the same numbers per model and per app.
  - **Your Tiiny does the counting,** for everything that uses it: this panel, Tiiny's own apps, your apps on
    Integrations, and programs that call the device directly. The numbers go back to when your Tiiny started counting,
    so they're there from the first look.
  - **Per app.** The panel now gives its name with its chat requests (*Tiiny Control Panel*), and requests it passes
    on for an app carry the app's name from Integrations. That's how your Tiiny tells them apart. What they used
    before this version is under *No name given*.
  - **Good to know:** your Tiiny keeps these names in its statistics, and the panel can't remove them there.
    Embeddings, pictures and speech aren't counted. A Tiiny with older software has no token statistics; the card then
    says so.

### Changed

- **Chat replies and Integrations show tokens read and written apart.** Under a reply you see how much the model read
  and how much it wrote, and for an agent's reply how many steps it took: every step reads the conversation again, so a
  runaway agent shows at once. Each app on Integrations shows the same two numbers.
- **Restoring a backup into an empty panel ticks "Also restore the panel's settings".** An empty panel is a move to
  another computer, so its settings come along. A panel with data keeps its own settings unless you tick it.

### Fixed

- **A backup of the panel's data brings your Integrations apps along**
  ([#6](https://github.com/0xStian/tiiny-control-panel/issues/6)).
  - **What happened:** the apps on Integrations weren't in a backup. After a move to another computer, Integrations
    was empty and every app needed a new key.
  - **Now:** a backup holds the apps: what each may use, its counters and the fingerprint of its key. Restoring it
    brings them back and their keys work again, so the apps themselves need no change. Integrations' own switches
    come with them: its port, apps on other computers, and Ollama apps without a key. No key is in a backup, because
    the panel only keeps fingerprints of app keys.
  - **The restore dialog** lists the apps by name, with a tick that starts on. **Add what's missing** leaves an app
    that's already here as it is. **Replace everything** swaps the list, after setting the old one aside with the
    data.
  - **Backups from before** still restore, and say they have no apps in them.
- **Tool calls from AI assistants count for their app.** An app that only used the MCP tools showed "Not used yet" on
  Integrations with 0 requests. Each tool call now counts as a request, and a question to a model adds its tokens.
- **Routines are listed where backups are.** They were backed up and restored all along, but neither the card under
  **System** nor the restore dialog showed them.
- **A restored routine that was due long ago is skipped** instead of running right after the restore, the same as
  when the panel starts.

## [1.4.3] - 2026-11-13

### Changed

- **The setups on Integrations use an address that works from where you are.** Opened from another computer while
  **Apps on other computers in your network** is on, they use the address you reached the panel by, with the
  gateway's port, and that's also the address shown for the listener. Before, they always said `127.0.0.1:8766`,
  which is right only for apps on the computer that runs the panel.

### Fixed

- **Requests sent in chunks are read in full** ([#4](https://github.com/0xStian/tiiny-control-panel/issues/4)). Some
  reverse proxies and other clients pass a request's body on in chunks, without saying how long it is
  (`Transfer-Encoding: chunked`).
  - **What happened:** the panel only read bodies that came with a length, so it took a chunked one as empty. Behind
    such a proxy, settings weren't saved although the panel answered OK, Log in asked for the password you had just
    typed, and the setup code was turned down as wrong. Uploads and the gateway for apps refused chunked requests. And
    what was left of a body could break the next request on the same connection.
  - **Now:** the panel and the gateway read chunked bodies wherever they read a body, with the same size limits.
    Broken chunks are refused. A connection that carried chunks is closed after the answer, and the answer says so, so
    a proxy doesn't reuse it. The same goes for a request whose body the endpoint had no use for: before, what was
    left of such a body was read as the start of the next request on that connection, which behind a proxy that
    shares its connections can be someone else's.
- **Apps on other computers reach the gateway through port mapping and NAT**
  ([#5](https://github.com/0xStian/tiiny-control-panel/issues/5)).
  - **What happened:** the gateway's listener for other computers only answered requests addressed to the one network
    address it listens on. Apps that reach it by another address got "403 Forbidden host": through a container's
    mapped port, a VM's NAT, a forwarded port or an SSH tunnel.
  - **Now:** it answers any IP address, with any port, like the panel in server mode. In server mode it also answers
    the names the panel answers (the server's own name and `TIINY_UI_PUBLIC_NAMES`), so apps can use
    `http://nas.local:8766`. Other names are still refused, against DNS rebinding, and the answer says what to use
    instead. Every request still needs an app key, and the listener on `127.0.0.1` hasn't changed.

### Security

- **Idle connections to the panel are closed after two minutes,** as the gateway's already were. Connections opened
  and left unused (by a stuck client, or on purpose) no longer hold a thread each for as long as the client likes.
  Answers, streams and uploads can still take as long as they need.
- **The gateway's answers say `X-Content-Type-Options: nosniff`,** like the panel's.

## [1.4.2] - 2026-11-13

### Fixed

- **Studio → 3D works with Hunyuan3D-2.1** ([#1](https://github.com/0xStian/tiiny-control-panel/issues/1)). It stopped
  after a few minutes with "The simplify step needs mesh, which an earlier step didn't produce."
  - **The cause:** the 3D steps were only tested with TRELLIS.2. Hunyuan3D-2.1 labels its meshes `mesh_glb` instead of
    `shape` as Tiiny's docs say, so the panel didn't recognise the shape it had just made.
  - **Also fixed for Hunyuan3D-2.1:**
    - **The texture step no longer gets stuck** at "Painting the texture (0%)". Once that step is done, Hunyuan3D's
      answer about it is over 64 MB, more than the panel read. The panel now reads only the start of such answers and
      asks for the list of files separately.
    - **Quality and Seed reach your Tiiny.** Before, every step ran with the model's defaults.
    - **Turning off Paint a texture** now gives you the simplified mesh. Before, it gave the unsimplified one, or "didn't
      return a 3D model file" with Simplify off too.
  - **With both 3D models loaded, a job runs on the one you chose.** Your Tiiny sends 3D requests that don't name a
    model to just one of them, and which one can change during a job. So after you'd tried both, a TRELLIS.2 job could
    run on Hunyuan3D-2.1 and stop with "Image-to-3D task not found", or the other way round. The panel now names the
    model in every request.
  - **An empty Seed box now really means random,** for every 3D model. Hunyuan3D's own default seed is always the same,
    so the same picture gave the same model every time. The gallery shows the seed used, so you can make a result again.
  - **If a step still can't find what it needs,** the error lists the files your Tiiny returned, so a report shows why.
- **OCR says plainly when your Tiiny can't read text with a model.**
  - **The cause:** TiinyOS 0.1.39 loads GLM-OCR, but answers every OCR request for it with "Endpoint not found". Tiiny's
    own `tiiny run ocr` gets the same error, so it needs a fix from Tiiny.
  - **What the panel says:** the Playground and the OCR tool for apps explain that, instead of the bare error.
  - **Ready for Tiiny's fix:** the panel now sends the model in the request body too, the way Tiiny's tool does.

## [1.4.1] - 2026-11-10

### Changed

- **Log in with your Tiiny's password, right in the panel.**
  - **What changed:** **Log in** opens a password box instead of a terminal.
  - **Where the password goes:** only to your Tiiny, with the same request `tiiny login` makes.
  - **Where the key goes:** the key your Tiiny answers with is saved where `tiiny login` keeps it.
  - **Tiiny's tool is still there:** it's one click away in the box.
- **The dashboard updates as soon as you log in** or change a setting, instead of on its next refresh a few seconds
  later.

### Fixed

- **You couldn't log in with Tiiny's tool 0.0.6**, released on 2026-11-10, while your Tiiny was unlocked.
  - **What happened:** `tiiny login` said "Already logged in" without getting a key, so the panel kept asking you to log
    in. That hit every new setup, like a fresh Docker data folder.
  - **Now:** logging in from the panel doesn't depend on the tool's version.
- **The Vault no longer says "Indexed" when your Tiiny says indexing failed.** Your Tiiny can answer "OK" with
  "success": false (Tiiny's tool checks for it since 0.0.6). You now see its reason instead, when you index a file and
  when the agent or an app saves one.
- **New chat, clicked right after opening Chat, could jump back to the previous chat** while the chat list was still
  loading. Now the chat you start or open while it loads stays open.
- **The Docker setup command could start an old image instead of the published one.**
  - **When:** an image with the same name was already on the machine, like an earlier test build.
  - **What you saw:** it ended with "unrecognized arguments: info" instead of the address.
  - **Now:** a new setup always downloads the newest image, and an image that no release made is replaced with the
    published one. If the panel still can't say where to open it, the command shows what the panel printed when it
    started.

## [1.4.0] - 2026-11-10

### Added

- **Run it on a home server.** The panel can now run all the time on a home server, a NAS or a Raspberry Pi, and you
  open it from your laptop and your phone. Routines then run around the clock.
  - **Server mode:** start it with `python3 tiiny_ui.py --server`. It listens on the network, and every device signs
    in once with a one-time link or QR code.
  - **Full or limited access for each device.** Full access for your own computers; limited for phones and other
    people at home, with the same rules as paired phones. **System → Devices** lists every device, and a removed device
    is signed out at once.
  - **Setting it up needs no log:** open the panel's address and type the setup code. It's only on the server, in
    `tiiny-data/setup-code.txt` (or `docker exec tiiny-panel tiiny-panel code`), so nobody else on your network can
    claim the panel.
  - **Sign-in links for more devices:** **Add a device** on a signed-in device, or `python3 tiiny_ui.py pair` on the
    server.
  - **Safe on your network:** it answers only IP addresses, the server's own name (like `nas.local`) and the names you
    list, so websites can't reach it through a name they control. HTTPS by default (see below), or with your own
    certificate, Tailscale or a reverse proxy.
- **HTTPS without setting anything up,** so the microphone works on every device (🎤 and meetings):
  - **Who gets it:** server mode (and the Docker image) and the phone listener of a normal install.
  - **How:** the panel makes its own certificate. Each device's browser warns once, and the panel explains that
    first: opening the `http://` address shows a page with a button to the `https://` one.
  - **What stays as it was:** the server itself can still use plain HTTP (health checks, a local browser, reverse
    proxies).
  - **Choices:** your own certificate still wins, and `TIINY_UI_TLS=off` switches it off.
- **One command for Docker:**
  `curl -fsSL https://raw.githubusercontent.com/0xStian/tiiny-control-panel/main/docker/setup.sh | bash`.
  - **What it does:** it sets up the folder and detects your user, group and time zone. It uses `sudo` only if your
    user can't use Docker. Then it starts the panel and waits for it.
  - **What it ends with:** the address, the setup code, and the exact commands to see them again or to get the newest
    version (`… | bash -s -- --update`).
  - **From a copy of the code,** `./docker/setup.sh` builds the image itself.
  - **On the server,** `docker exec tiiny-panel tiiny-panel info` shows the same thing.
- **A Docker image,** for x86-64 and 64-bit ARM, at `ghcr.io/0xstian/tiiny-control-panel`: the same panel in server
  mode, started with one `compose.yaml`.
  - **It sets itself up:** the first start installs Tiiny's own command-line tool with Tiiny's installer, and
    everything is kept in one folder.
  - **It runs as your user,** not as root, and only sees the folders you give it.
  - **Updating:** `docker compose pull && docker compose up -d`. The panel still tells you when a new version is out,
    and what's new.

### Changed

- **"The server" instead of "this computer"** in server mode, wherever the agent's tools, folders and approvals mean
  the machine the panel runs on. *Open on computer*, the app-menu entry and **Stop the panel** aren't offered there.

- **A reply that has to wait says why.** Your Tiiny answers one request at a time per model (measured), so a reply can
  wait behind a code review, a routine or an app using the same model. It now says who's first, instead of showing only
  the typing dots. The user guide explains how your Tiiny takes turns, for app and agent builders too.

### Fixed

- **Find my Tiiny found nothing on some networks,** where a firewall or the Wi-Fi swallows the answers to its search
  (Fedora's firewall does). It now also asks each address on your home network directly.
- **A plain-HTTP visit to an HTTPS port** no longer prints an error in the panel's log.
- **A short chat message no longer wraps its last letter onto a new line** ("hell" / "o"): the bubble was a little
  narrower than its own text.
- **When your Tiiny refuses to delete a model,** the panel now shows its reason, like "Embedding models are protected
  and cannot be deleted." (your Tiiny keeps the model the Vault needs), instead of only "Delete … failed".

## [1.3.0] - 2026-11-08

### Added

- **Replies keep going when you close the tab.** The panel on your computer now writes chat and agent replies, not
  the browser tab:
  - **Close the tab, reload, or lock your phone,** and the reply carries on. Open the chat again and it's there, or
    still coming in.
  - **Across devices:** a reply started on your computer shows up live on your phone, and the other way round. A dot
    in the chat list marks a chat with a reply being written.
  - **Approvals wait for you,** from the computer or a paired phone, and a desktop notification says so while the panel
    is open in the background. Commands, file changes and opening things on the computer can only be allowed on the
    computer.
- **Routines,** on a new page: the panel does things by itself on a schedule.
  - **Agent prompts,** like a morning briefing on weekdays at 08:00, each run in the routine's own chat. Only the tools
    you tick run by themselves; any other is refused for that run, and commands and file changes wait for your OK.
  - **Code reviews of a folder,** for example every Friday, saying what's new since the last run.
  - **When:** every day, on weekdays, on the days you pick, or every few hours, in local time. **Run now** any time.
  - **Careful with your Tiiny:** they never unload your models, and what they load is unloaded again 10 minutes after
    its last use. When your Tiiny is off or locked, a run waits and tries again every 10 minutes. A run missed while
    the panel was off runs once when it starts, if it's less than 12 hours late.
- **See what a code review is doing.** Its progress card shows:
  - which file and part it's reading, and about how long is left;
  - what the model is writing, as it writes;
  - what it found so far.

  The bar moves part by part, so a big file moves it too.

### Changed

- **The agent's tools run in the panel** now, with the same tools, approvals and decision-model help as before.
- **The Dashboard names replies and routines:** *Chat: Trip plans*, *Routine: Morning briefing*, with **Open**.

### Fixed

- **Your Tiiny could unload one of your models by itself.** It keeps the shares it lists for the loaded models at 100%
  at most, even when memory is still free, and the 1.2.0 planner only counted the memory in use. So, for example, a
  code review's check of its findings could unload your chat model. The panel now counts both ways and loads only
  what fits by both, and **Make room** offers to unload enough.

## [1.2.0] - 2026-11-08

### Added

- **Apps get their own keys.** Apps on your computer that speak the OpenAI, Anthropic or Ollama API now connect to the
  panel's gateway at `http://127.0.0.1:8766` instead of to the device:
  - **One key per app,** made under **Integrations**, with what it may use (chat, embeddings, pictures, speech, OCR,
    decisions, your Vault, tools) and revocable any time. Apps no longer need the device's own key, which can also
    manage the device.
  - **Models load when an app asks for them:** by default only if they fit, or after unloading idle models if you allow
    that for the app. They're unloaded again 10 minutes after the app's last request, unless you choose otherwise.
  - **You see who's working:** the Dashboard names the app while it works, and Integrations shows each app's use.
  - **Ollama apps** get the model list and details they ask for. Ones that can't send a key can be allowed, from this
    computer only.
  - **Apps on other computers** in your network, if you switch that on.
- **Your Tiiny's tools for AI assistants (MCP).** Claude Code, Claude Desktop, Cursor, OpenClaw, Hermes Agent and other
  MCP clients can:
  - ask a local model;
  - make and edit pictures;
  - transcribe recordings, read text aloud, and read the text in pictures;
  - search your Vault and save to it;
  - ask decision models and check the device.

  They connect over HTTP (`/mcp` on the gateway) or stdio (`python3 tiiny_ui.py mcp`). Both the current MCP version
  (2026-07-28) and the earlier ones work.
- **Setups for each app,** filled in with the gateway's address and the app's key: Claude Code, Claude Desktop, Cursor,
  OpenClaw, Hermes Agent, Open WebUI, Continue, Zed, aider, `llm`, Obsidian Copilot, Ollama apps and your own code.

### Changed

- **One planner for NPU memory.** Whether a model fits, and what could be unloaded to make room, is now decided in one
  place, from the NPU card's own numbers. That place serves the page, background jobs (Studio, code reviews, projects,
  meetings, decisions), apps and tools. Models load one at a time, so several apps asking at once don't trip over each
  other. A job that can't fit now says plainly why, instead of failing at the device.
- **Integrations** now puts the device's own key under "Talk to the device directly (advanced)".

## [1.1.0] - 2026-11-08

### Added

- **Panel updates.** **System → Tiiny Control Panel** shows which version you have and checks GitHub for a new one when
  you ask, or once a day if you switch that on. It shows what's new, then updates itself:
  - **A git copy:** it runs `git pull`, the same as you would.
  - **Any other copy:** it downloads the release, checks it and swaps the files, keeping the old version in `.previous/`.

  Then **Restart now**, and the page reloads by itself. Your chats, projects and settings aren't touched.
- **Backups of the panel's own data.** **System → Your panel's data** downloads your chats, projects, meetings, Gallery
  and code reviews as one ZIP file, optionally with the performance history. Restoring one either adds what's missing
  or replaces everything; the current data is set aside first. API keys and sign-ins are never in a backup.
- **Voice in chat.**
  - **🎤 in the message box:** say your message, and a speech recognition model on your Tiiny writes it down in the box
    for you to check and send.
  - **🔊 Read aloud under each answer:** a voice model on your Tiiny speaks the answer, leaving out code and Markdown.
  - **Models are unloaded again afterwards.** When 🎤 or 🔊 had to load its model, the panel unloads it 2 minutes
    after its last use, even if you close the page. A model that was already loaded stays loaded.
  - **Chat ⋮ → Voice…** picks the models and the voice, and how long to wait before unloading (or not to).
- **Releases on GitHub.** Each version is published as a GitHub release from the changelog. That's what the update
  check looks at.
- **Background cut-out for 3D.** Studio → 3D cuts the object out of your picture with FLUX.2-klein Background-Remove
  on your Tiiny, shows the cut-out before the 3D run, and sends it with a transparent background, so the background
  stays out of the model. The device's own background step needs a model that TiinyOS 0.1.39 doesn't have
  (BiRefNet). Without the add-on, the 3D page links to it in the model store.
- **Download counts in the model store.** Every store model shows how often it's been downloaded, and the store can be
  sorted by **Most downloaded**.

### Changed

- **System → Device backup** is the new name of the device's backup card. It sits next to **Your panel's data**.

### Fixed

- Image add-ons made for one job (Background-Remove, Object-Remove, Outpaint) are no longer picked for general image
  edits by the agent, and the Playground says what they're for.
- Following a link to a page of the panel while it was still signing the browser in no longer sends a burst of
  refused requests.

## [1.0.0] - 2026-11-06

The first public release.

### Added

- **Dashboard.** **Right now**: what the device is working on and for whom. The panel's own chats, pages and background
  jobs are named, with a link and their progress; other apps show by name, and models loading or downloading are
  listed too. Each task has Stop or Cancel. Also: live NPU, CPU, memory and disk use (the NPU numbers read from the
  NPU card itself); the loaded models with an NPU-memory bar; history charts from 15 minutes to 7 days; speed per
  model; quick actions. The agent's device check says what's running as well.
- **Models.** Load and unload, download from the model store, import from Hugging Face, benchmark and delete.
  The panel measures how much NPU memory each model really uses, offers to make room when a model doesn't fit, and can
  unload idle models (with pins for the ones to keep).
- **Chat.**
  - Streaming answers with a live, scrollable thought process.
  - Images and documents as attachments.
  - Files pinned to a chat, with clickable citations.
  - Answers from the Vault and your profile.
  - Instructions per chat.
- **Agent mode.**
  - Tools: search the web, the Vault and project files, read web pages, check the device, load and unload models,
    make images, calculate.
  - Approvals before anything changes.
  - Never unloads the model it runs on; swaps out a big chat model temporarily to make an image.
  - Web search (DuckDuckGo with no account, or Brave Search or your own SearXNG), so it reads real pages
    instead of guessing addresses; it can also save a web page to the Vault.
  - Searches your past chats, meeting notes and transcripts, and the Gallery, and opens what it finds.
  - Edits images ("make it night time"): the last one in the chat, an attached picture, or one from the Gallery.
  - A switch for every tool under System → Agent tools; switched-off tools are never offered to the model.
  - Optional, with `--allow-commands`: run commands, and find, open, read and write files on your computer,
    asking before every command, file change and file it opens.
- **Projects.** Workspaces with their own instructions, model, files, web pages, a linked folder and an editable memory.
- **Vault.** Upload and index files, search by meaning, save web pages (also with a bookmark button).
- **Meetings.** Live transcripts from the microphone or a recording, and notes written by a model on your device:
  overview, decisions, action items and open questions.
- **Code review.**
  - Security and bug review of a folder, ZIP or project by a model on your device.
  - A pattern scan for secrets and risky calls.
  - Findings with suggested fixes.
  - Exports as Markdown, SARIF and JSON.
  - Pauses and resumes if the device goes away.
- **Playground.** Make and edit images, text to speech (describe a voice, copy a voice from a recording, or a
  built-in voice, whichever the model supports), transcription, OCR, embeddings and reranking.
- **Studio.** Songs (preview, full song, separate tracks), image to 3D with a 3D viewer, and video when a video
  model is installed.
- **Gallery.** Everything the device made, kept on your computer, with hand-offs to editing, chat, 3D and video.
  Select several items (click, Shift-click or Select all) to delete them or add them to your favorites together.
- **Integrations.** Ready-to-copy setups for apps and code that speak the OpenAI, Anthropic or Ollama API, with a
  test for each.
- **Decision models (KnowLine, d3).** Models that answer yes/no, pick-one and score questions with a probability for
  each answer (`/v1/systemone`, TiinyOS 0.1.39). The panel uses one, when it fits next to the loaded models, to:
  - offer the agent only the tools a message needs, and add risk notes to commands it wants to run;
  - decide whether to think (chat's **Auto** thinking);
  - leave out Vault passages that don't fit the question;
  - double-check code-review findings (*Likely real*, *Hide unlikely*);
  - tag Gallery pictures;
  - skip project-memory updates with nothing to remember;
  - list a meeting's action items, decisions and open questions.
  A Playground **Decide** tab, a **System → Decision models** card with a switch per feature, and Integrations
  examples. Without a decision model everything works as before.
- **Device management.** Connectors, Wi-Fi, finding devices, account and login, backup and restore, firmware
  updates, power, and a real terminal for the `tiiny` command-line tool.
- **Firmware updates without the CLI.** System → Firmware talks to the device's upgrade service directly: what's new,
  Install (the device downloads and checks the update, then installs it) with step-by-step progress through the
  restart, Stop while downloading, and Restart now when an update needs one more restart. `tiiny upgrade` (CLI v0.0.5) fails with HTTP 404 on TiinyOS 0.1.38's new upgrade service.
- **Clear device states.** The panel tells you when the device is locked after a restart, starting up, or offline.
- **Phones.**
  - A phone layout.
  - Pairing a phone with a QR code.
  - Installing as an app.
  - Desktop notifications.
  - An app-menu entry on Linux.
- **Runs anywhere Python does.** It works on any common Linux distribution with Python 3.8 or newer, without
  installing anything else.

### Security

- **Browser sign-in.** The panel only works in a browser it signed in with a one-time link, so other programs and
  user accounts on the computer can't use it. See [SECURITY.md](SECURITY.md).
- **Start-up options for programs.** The `tiiny` program and its config file can only be set when starting the panel
  (`--tiiny`, `--cli-config`).
- **A safer subset for phones.** No panel settings, terminals, folder browsing, local folders in reviews and projects,
  API key, or fetching local-network addresses.

[Unreleased]: https://github.com/0xStian/tiiny-control-panel/compare/v1.7.1...HEAD
[1.7.1]: https://github.com/0xStian/tiiny-control-panel/compare/v1.7.0...v1.7.1
[1.7.0]: https://github.com/0xStian/tiiny-control-panel/compare/v1.6.0...v1.7.0
[1.6.0]: https://github.com/0xStian/tiiny-control-panel/compare/v1.5.1...v1.6.0
[1.5.1]: https://github.com/0xStian/tiiny-control-panel/compare/v1.5.0...v1.5.1
[1.5.0]: https://github.com/0xStian/tiiny-control-panel/compare/v1.4.3...v1.5.0
[1.4.3]: https://github.com/0xStian/tiiny-control-panel/compare/v1.4.2...v1.4.3
[1.4.2]: https://github.com/0xStian/tiiny-control-panel/compare/v1.4.1...v1.4.2
[1.4.1]: https://github.com/0xStian/tiiny-control-panel/compare/v1.4.0...v1.4.1
[1.4.0]: https://github.com/0xStian/tiiny-control-panel/compare/v1.3.0...v1.4.0
[1.3.0]: https://github.com/0xStian/tiiny-control-panel/compare/v1.2.0...v1.3.0
[1.2.0]: https://github.com/0xStian/tiiny-control-panel/compare/v1.1.0...v1.2.0
[1.1.0]: https://github.com/0xStian/tiiny-control-panel/compare/v1.0.0...v1.1.0
[1.0.0]: https://github.com/0xStian/tiiny-control-panel/releases/tag/v1.0.0
