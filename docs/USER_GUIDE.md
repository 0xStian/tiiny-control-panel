# User guide

Everything about setting up and using the Tiiny Control Panel, page by page.
For the short version, see the [README](../README.md).

## Contents

- [What you need](#what-you-need)
  - [Debian, Ubuntu, Fedora, Arch and other Linux](#debian-ubuntu-fedora-arch-and-other-linux)
- [Set up, step by step](#set-up-step-by-step)
- [Your first five minutes](#your-first-five-minutes)
- [The dashboard](#the-dashboard)
- [The pages, one by one](#the-pages-one-by-one)
  - [Models](#models) · [Chat](#chat) · [Agent mode](#agent-mode) · [Projects](#projects) · [Vault](#vault) · [Meetings](#meetings) · [Routines](#routines)
  - [Code review](#code-review) · [Playground](#playground) · [Studio](#studio) · [Gallery](#gallery)
  - [Connectors](#connectors) · [Integrations](#integrations) · [Network](#network) · [Account](#account) · [Terminal](#terminal) · [System](#system)
- [Convert a model](#convert-a-model)
- [Decision models](#decision-models)
- [Your Tiiny away from home](#your-tiiny-away-from-home)
- [Use it from your phone](#use-it-from-your-phone)
- [Install it as an app, or start it automatically](#install-it-as-an-app-or-start-it-automatically)
- [Run it on a home server (server mode and Docker)](#run-it-on-a-home-server-server-mode-and-docker)
- [Your data and privacy](#your-data-and-privacy)
- [Good to know about the device](#good-to-know-about-the-device)
- [Troubleshooting](#troubleshooting)
- [How it works](#how-it-works)

---

## What you need

| | |
|---|---|
| **A Tiiny device** | New or already activated. |
| **A Linux computer** | Any common distribution: Debian, Ubuntu, Mint, Fedora, Arch, openSUSE…, on a normal PC (x86-64) or 64-bit ARM. It must be on the **same network** as the Tiiny, or connected to it with a **USB-C** cable. |
| **Python 3.8 or newer** | Almost every Linux system has it. Check with `python3 --version`. Nothing else needs installing: the panel uses only Python's standard library. Tested with Python 3.8 to 3.14. |
| **The `tiiny` command-line tool** | The official one. Step 2 below installs it. |
| **A web browser** | Chrome, Edge, Firefox or Safari. Also on your phone, if you want. |

The panel is these files and folders. Keep them together:

```
tiiny_ui.py      the program you start
tiinyui/         the server side
static/          the pages your browser shows
docs/            only the pictures for this README (not needed to run it)
```

### Debian, Ubuntu, Fedora, Arch and other Linux

The panel is plain Python, so it runs the same on every distribution. Only a few commands differ:

| | Debian, Ubuntu, Mint | Fedora | Arch, Manjaro |
|---|---|---|---|
| Install Python and curl, if missing | `sudo apt install python3 curl` | `sudo dnf install python3 curl` | `sudo pacman -S python curl` |
| Python version you get | Debian 11: 3.9 · Debian 12: 3.11 · Ubuntu 20.04: 3.8 · 22.04: 3.10 · 24.04: 3.12 | 3.12 or newer | the latest |
| Let your phone through the firewall ([why](#use-it-from-your-phone)) | `sudo ufw allow 8765/tcp` (only if ufw is on) | `sudo firewall-cmd --add-port=8765/tcp` | nothing on plain Arch; with ufw (Manjaro, or if you added it): `sudo ufw allow 8765/tcp` |
| Faster PDF reading (optional) | `sudo apt install poppler-utils` | `sudo dnf install poppler-utils` | `sudo pacman -S poppler` |

Good to know:

- **Your shell.** The `tiiny` installer adds itself to `~/.profile` and `~/.bashrc`. If you use **zsh** or **fish** (common on Arch), see step 2 below.
- **Alpine and other musl-based systems.** The `tiiny` command-line tool is built for glibc, so it needs `gcompat`. The panel itself runs anywhere.
- **Systems without systemd** (Alpine, Void, Devuan…). Use your desktop's autostart, or **System → Add to the app menu**, instead of the systemd service [below](#install-it-as-an-app-or-start-it-automatically).
- **Tested on:** Fedora, with Python 3.8, 3.9, 3.10, 3.11, 3.12 and 3.14. Debian and Arch use the same code paths, but haven't been tried on a real machine.

---

## Set up, step by step

### 1. Put the panel on your computer

Download it with git (or use **Code → Download ZIP** on GitHub and unpack it):

```bash
git clone https://github.com/0xStian/tiiny-control-panel.git
cd tiiny-control-panel
```

### 2. Install the `tiiny` command-line tool

```bash
curl -fsSL "https://tiiny-cli.tiiny.cloud/install-linux.sh" | bash && source ~/.profile
```

Check that it worked. This should list commands like `login`, `ls`, `load` and `status`:

```bash
tiiny --help
```

**`tiiny: command not found`?** The installer only adds `tiiny` to `~/.profile` and `~/.bashrc`, so open a new terminal first. On **zsh**, add
`export PATH="$HOME/.local/tiiny/bin:$PATH"` to `~/.zshrc`. On **fish**, run `fish_add_path ~/.local/tiiny/bin`.
The panel finds `tiiny` in `~/.local/tiiny/bin` either way.

### 3. Connect to your Tiiny

**A brand-new device** must be activated first, and activation only works over **USB-C**:

1. Plug the Tiiny into your computer with the USB-C cable and switch it on.
2. Find it with `tiiny scan`. Copy its address from the **IP Address** column.
3. Select it with `tiiny connect <the address>`.
4. Activate it with `tiiny init`. You choose a username and a password, and how you'd recover a forgotten password:
   - **by email** (needs Wi-Fi), or
   - **local only**. Then a forgotten password can't be recovered, so write it down.

**An already activated device** can also be found over your network:

```bash
tiiny scan                  # lists the Tiiny devices it can see
tiiny connect 192.168.1.50  # use your device's address from the list
```

### 4. Log in

```bash
tiiny login
```

Enter the username and password you chose when you activated the device. You get 3 attempts before the device
locks you out. The command-line tool saves an API key in `~/.local/tiiny/config.json`. The panel reads it from there,
so you never type it into the panel.

You can also log in from the panel: **Log in** asks for the password, sends it only to your Tiiny, and saves the key in
the same place. Use that if `tiiny login` says "Already logged in" but the panel still asks you to log in: Tiiny's tool
0.0.6 (November 2026) says that without getting a key whenever your Tiiny is already unlocked.

> You can also do steps 3 and 4 inside the panel: **Network → Scan for devices**, then **Account → Log in**
> (or **Activate a new device**). They run the same commands in a terminal inside the page.

### 5. Start the panel

```bash
python3 tiiny_ui.py
```

Your browser opens the panel at **http://127.0.0.1:8765**, already signed in. The terminal shows something like:

```
Tiiny Control Panel 1.0.0
  tiiny CLI : /home/alex/.local/tiiny/bin/tiiny  (tiiny-cli-linux-amd64-v0.0.5)
  device    : 192.168.1.50  (from tiiny CLI config)
  API key   : found in tiiny CLI config
  your data : /home/alex/.local/share/tiiny-ui
  open      : http://127.0.0.1:8765/  (your browser opens it, signed in)
Press Ctrl+C to stop.
```

Leave that terminal open while you use the panel. **Ctrl+C** stops it. If you start it a second time, it just opens
the one that's already running.

**Signing in.** Other programs and user accounts on your computer can reach `127.0.0.1` too, so the panel only works in
a browser it has signed in. You don't need to do anything: every time you start the panel (from a terminal or your
app menu), it opens your browser with a one-time sign-in link. The browser stays signed in after that, even when the
panel restarts, so bookmarks keep working. If a page ever says *This browser isn't signed in*, start the panel again.

**Options**

| Option | What it does |
|---|---|
| `--port 9000` | Use another port (default 8765, or the `TIINY_UI_PORT` environment variable). |
| `--no-browser` | Don't open a browser window. The terminal shows a one-time sign-in link instead. |
| `--tiiny /path/to/tiiny` | Use a `tiiny` program that isn't in the usual places (or set `TIINY_BIN`). For safety, this can only be set here, not in the page. |
| `--cli-config FILE` | Use another config file for the `tiiny` tool (default `~/.local/tiiny/config.json`). |
| `--allow-commands` | Let agent mode run commands and read and write files on this computer. It asks before every command and file change (see [Agent mode](#agent-mode)). |
| `--verbose` | Log every request in the terminal. |
| `--tls-cert cert.pem --tls-key key.pem` | Use your own certificate for the phone listener's HTTPS, instead of the one the panel makes itself (see [phones](#use-it-from-your-phone)). |
| `--no-tls` | Phones (and server mode) use plain HTTP instead of HTTPS. Phones then can't use the microphone. Also `TIINY_UI_TLS=off`. |
| `--host` | Listen on another address. Don't: anyone who can reach it could control your device. Use the phone pairing instead. |

---

## Your first five minutes

1. **Load a model.** Open **Models** and press **Load** on a chat model (types *Text Generation* or *Image-Text-to-Text*). `Qwen3-8B` is a good, fast first choice.
2. **Chat with it.** Press **Chat** on that model, type a message and press Enter.
3. **Give it your documents.** Drop a PDF onto the **Vault** page. Then tick **Use my Vault** under the chat box, and the model answers from your files.
4. **Try the agent.** Switch on **Agent** in a chat and ask *"How busy is my Tiiny right now?"*. It checks the device itself.
5. **Make something.** Open **Playground** to create an image, or **Studio** to write a song.

Models have to be **loaded into the NPU's memory** (the device's AI chip) before you can use them, and that memory is
shared. Most of the time the panel takes care of it: it loads a model when you need it and asks before unloading
another one to make room.

---

## The dashboard

![The dashboard](images/dashboard.png)

1. **Pages.** Every part of the panel. On a phone this list is behind the ☰ button.
2. **Device status.** Green means your Tiiny is online. It turns into a warning like *Locked · log in to unlock*, *Device offline* or *Log in required* when something needs you. Click it to come back to the dashboard.
3. **Activity.** A log of every request and `tiiny` command the page ran, with the output. Useful when something fails.
4. **Right now.** What your Tiiny is working on, one line per task: the kind of work (a chat, an image, a decision, …),
   the model, who asked for it and how long it has been running. When nothing runs it says *Idle*, with what ran last.
   - **This panel's work is named.** You see *Chat: Trip plans*, *Routine: Morning briefing*, *Reviewing my-project*
     or *Making an image · Playground*, with **Open** to go to that chat or page. Background jobs (chat replies, code
     reviews, Studio renders, meeting notes, project indexing, Gallery tags) show their progress, and a reply that
     waits for your OK says so.
   - **Other programs** show by name when the device knows them (for example *KiloCode* from the Agent Store). Anything
     else that uses the device's API shows as *Another app or computer*.
   - Models loading or downloading show here too, with their progress.
   - **Stop** stops everything running on that model (it asks first and lists what will stop); the model stays loaded.
     **Cancel** stops one of the panel's background jobs. After a Cancel, the device may still finish the request it
     was in the middle of; the line then says so, and **Stop** ends it right away.
5. **Live monitor.** Opens `tiiny top` in a terminal window.
6. **Resources.** Live NPU, CPU, memory and disk use of the device. The NPU numbers come from the NPU card your
   models run on (LQ50-48GB). It only reports while a model is loaded, so with nothing loaded it shows as idle.
   A Tiiny with the update of late November 2026 (TiinyOS 1.1, Service 0.1.56 and later) says memory as a
   percentage only.
7. **Loaded models.** Which models are in the NPU's memory, how much each one takes, and buttons to chat with or unload them.
8. **Quick actions.** Shortcuts: chat, add files, get models, stop all tasks, restart or shut down the device.

Further down the dashboard you'll find **History** (charts of the last 15 minutes to 7 days), **Token usage** and **Speed** (how fast each model answers your chats, and the apps you connected on Integrations).

**Token usage** shows how much text your models read and wrote. Models count their work in tokens, which are pieces of
words.

![Token usage](images/token-usage.png)

- **Read and written.** *Read* is what a model was given: your message, the conversation so far, files, and what
  tools found. *Written* is its thinking and its answer.
- **Today, 7 days, 4 weeks or All time.** Each shows the totals, a bar per day, and the same numbers per model and
  per app. **Show the numbers** has the days as a table.
- **Your Tiiny does the counting,** for everything that uses it: this panel, Tiiny's own apps, your apps on
  Integrations, and programs that call the device directly. So the numbers also cover what never went through the
  panel, and they go back to when your Tiiny started counting.
- **By app.** The panel's own chats, routines and code reviews are *Tiiny Control Panel*. Each app on
  [Integrations](#integrations) has a row of its own. *No name given* is everything that didn't say who it was. That
  includes what this panel and your apps used before version 1.5.0, when they didn't give their names yet.
- **Not counted:** embeddings, pictures and speech.
- **All time** has totals only: the Tiiny keeps no split into read and written there.
- **A Tiiny with older software** has no token statistics. The card then says so.

---

## The pages, one by one

### Models

![Models](images/models.png)

1. **On this device / Model store.** Your downloaded models, or the store to download new ones (the device needs internet access over Wi-Fi or Ethernet).
   Store models show how many times they've been downloaded (⤓) and liked (♥); sort by **Most downloaded** to see the
   popular ones. The panel remembers the order you pick.
2. **Convert a model.** Get a model from Hugging Face that isn't in the store, or add a model file somebody gave you.
   See [Convert a model](#convert-a-model).
3. **NPU memory.** How full the NPU's memory is and which model takes how much. Two big models often don't fit together.
4. **Unload idle models.** Switch this on and the panel unloads models nobody used for a while. Click the ☆ next to a model to keep it loaded anyway.
   Models that 🎤 or 🔊 or an app loaded just for themselves are unloaded again even with this off (see [Chat](#chat) and [Integrations](#integrations)).
5. **Filters** by type: chat models, speech recognition (ASR), image, music, 3D, [decision models](#decision-models)
   (*Text Classification*) and more.
6. **A loaded model**: **Chat** opens a chat with it, **Unload** frees its memory. The **⋮** menu has *Details*, *Interrupt current task*, *Benchmark speed*, *Copy model ID* and *Delete from device*.
   A decision model has **Try it** instead of Chat: it opens the Playground's Decide tab.
7. **Load** puts a model into NPU memory. Each card shows its size, its share of NPU memory and how long it takes to load.

If a model doesn't fit next to the loaded ones, a **Make room** dialog suggests which ones to unload (least recently
used first) and shows how full the NPU will be afterwards.

**Your Tiiny keeps its own count.** The shares it lists for the loaded models (the percentages on the cards) may add
up to 100% at most. Loading one more would make the Tiiny unload a model by itself, even when the memory bar isn't
full, because models often use less than their listed share. So the panel counts both ways, and only loads a model
when both leave room.

### Chat

![Chat](images/chat.png)

1. **Your chats.** **New chat** starts one; the folder button opens Projects. The list can show all chats or one project's.
2. **Model.** Which model answers. *Auto* lets the device pick a loaded one. The model loads by itself when you send.
3. **Thinking.** For models that can reason before answering. Some models always think; then you see a badge instead.
   With a [decision model](#decision-models) on your Tiiny, **Auto** decides for each message whether to think and how much.
4. **Agent.** Lets the model use tools. See [Agent mode](#agent-mode).
5. **Files.** Pin documents to this chat: uploads, Vault files or web pages. Answers then quote them with clickable sources like **[1]**.
6. **Instructions.** Standing instructions for this chat, for example *"answer in British English"* or *"you are a patient maths tutor"*.
7. **Thought process.** The model's reasoning. It's open and follows the newest thoughts while the model thinks, and folds away when the answer starts. Scroll it, or open and close it, as you like. If you'd rather not watch the thinking, close the box once while a model thinks: later replies then think with it closed, showing only "Thinking…". Open one while it thinks to see the thoughts again.
8. **Message box.** **Enter** sends, **Shift+Enter** starts a new line. The 📎 button attaches images (for vision models), text files and documents. You can also paste or drop them.
9. **Use my Vault** looks up passages in your Vault for every message, and a [decision model](#decision-models) leaves out
   the ones that don't fit the question. **Use my profile** tells the model about you (from *Account → Personalization profile*).
10. **🎤 Say your message.**
    - **Recording:** press it and talk. Press it again (or Enter) when you're done; it stops by itself after 2 minutes, and
      **Esc** throws the recording away.
    - **Writing it down:** a speech recognition model on your Tiiny (for example Whisper) writes down what you said in
      the message box, so you can check it before you send.
    - **A secure page:** the microphone only works on one. On this computer it always is; on a phone you need
      [HTTPS](#use-it-from-your-phone).
11. **🔊 Read aloud.** A voice model on your Tiiny (for example Qwen3-TTS) speaks the answer, leaving out code, Markdown and
    citations. It starts after a few seconds and makes the next part while it speaks. **Stop** ends it.

**When you're done with 🎤 or 🔊**, a model it had to load is unloaded again, 2 minutes after its last use, even if
you close the page:
- **Models that stay loaded:** one that was already loaded before, and one you start using somewhere else in the
  meantime (Meetings, the Playground).
- **Keeping it yourself:** **Keep loaded** on the model's card (Dashboard, Models).
- **Changing it:** **⋮ → Voice…** sets the wait (straight away, 2 or 10 minutes) or keeps the models loaded.

The **⋮** menu (top right of the chat) can:
- rename the chat, move it to a project, or copy it as Markdown;
- set up the **Voice**: which models write down what you say and read answers aloud, the language you speak, how the
  voice sounds, and when the models they had to load are unloaded again;
- clear the chat or delete it.

Under each answer: **Copy**, **Read aloud**, **Regenerate**, and how many tokens the model read and wrote, and how
fast. In [agent mode](#agent-mode) the model reads the conversation again at every step, so *read* adds up over the
steps. A reply that read far more than you'd expect took many steps; the line says how many.

**Replies keep going without the page.** The panel on your computer writes each reply, not the browser tab:
- **Close the tab, reload, or lock your phone,** and the reply carries on. Open the chat again and it's there, or still
  coming in where it is.
- **On another device:** a reply started on your computer shows up live on your phone, and the other way round.
- **A dot in the chat list** marks a chat with a reply being written; an orange one means it's waiting for your OK.
- **Stop** stops the reply and the model at once.

### Agent mode

With **Agent** switched on, the model can use tools on your behalf:

| Reads (runs straight away) | Goes to the internet or changes something (asks first) |
|---|---|
| Search the Vault, search and read a project's files | Search the web, read a web page |
| Search and open your past chats, meetings and Gallery | Save a note or a web page to the Vault |
| Check the device (memory, loaded models), list the models | Load or unload a model |
| Calculator, current date and time | Make an image, edit an image |

**Fewer tools, better picks.** With a [decision model](#decision-models) on your Tiiny, the agent first works out which
kinds of tools a message could need (web, your files and history, the device, images, this computer) and only gets
those, so smaller models choose better. The message says which ones it got. Commands it wants to run also get a
plain risk note on the approval card ("thinks it deletes or overwrites files"); you're still asked every time.

**Your history.** Ask about something from before ("what did we decide in Monday's meeting?", "find the teapot
picture") and the agent searches your saved chats, meeting notes and transcripts, and the Gallery, then opens the
right one. Each result links to it.

**Editing images.** "Make it night time" changes the last image in the chat, a picture you attached, or one the agent
found in your Gallery. The approval card shows which picture. The result keeps the picture's shape, goes into the
Gallery next to the original, and needs an image model that can edit (Qwen-Image, FLUX, HiDream or SenseNova).
Add-ons made for one job, like FLUX.2-klein Background-Remove, aren't used for this; Studio → 3D uses that one for its
cut-outs.

**Searching the web.** The agent searches first and then reads the most useful results, so it works with real
addresses instead of guessing them. Each search step lists the links it found; click one to open it. Searches go to
DuckDuckGo by default, with no account needed. Under **System → Agent tools** you can switch to
[Brave Search](https://api-dashboard.search.brave.com/) (needs an API key) or your own
[SearXNG](https://docs.searxng.org/) server, which can include Google's results. Only the search words go to the
search engine. (Google's own search API is closed to new users and shuts down in January 2027, so it isn't offered
directly.)

**Working on your computer (off unless you turn it on).** Start the panel with `--allow-commands` and the agent can
also run commands, find files, open them, and read and write them on this computer:

```bash
python3 tiiny_ui.py --allow-commands
```

- **It asks before every command, every file change and everything it opens**, showing the exact command (with its
  folder and time limit), the file and its new text, or what it will open. There's no *Always* button for these, and
  *never ask in this chat* doesn't skip them. Finding and reading files ask like reading a web page does.
- **Finding files** looks in your home folder (or a folder the agent picks), by name or by text inside the files, and
  skips hidden folders. **Opening** shows a file or folder in its usual app, or a link in your browser. It never runs
  programs or scripts.
- Commands run as you, in your home folder unless the agent picks another one, with no terminal and no input. They
  stop after a time limit (2 minutes unless the agent sets another, at most 15), and **Stop** ends them.
- **sudo can't work**: there's nowhere to type a password. The agent tells you to run admin commands yourself.
- Risky-looking commands (deleting many files, running a script from the internet, stopping programs) come with a
  warning on the approval card. Read what you approve: the agent can make mistakes.
- Phones never get these tools, even when they're on.

**Answering from your phone.** A step that waits for your OK waits until you answer, from the computer or a paired
phone, even with no page open. The chat list's dot turns orange, and a desktop notification says so when a panel page
is open in the background. Commands, file changes and opening things on the computer can only be allowed on the
computer; a phone can still say **Don't**.

**Choosing which tools it may use.** **System → Agent tools** (or *Agent tools…* in a chat's **⋮** menu). A tool
that's off is never offered to the model, in any chat, so it can't use it. Turning *Past chats, meetings, Gallery*
off keeps the agent out of your history, for example. Phones can't change these.

![System → Agent tools](images/agent-tools.png)

1. One row per kind of tool: the web, your files, the device, images, this computer and small helpers.
2. **✓** The agent may use this tool. Click the pill to switch it off; it's saved straight away (*✓ Saved* shows at
   the top right).
3. **+** This tool is off. Click to switch it back on.
4. The computer tools are greyed out until you start the panel with `--allow-commands`. The switches can only take
   tools away, never add these.
5. **Web search**: which search engine the agent uses (DuckDuckGo, Brave Search or SearXNG), with a test search.
6. **Commands on this computer**: whether the agent may work on this computer, and how to allow it.

![The agent asking before it acts](images/agent-approve.png)

1. The **Agent** switch.
2. What the agent wants to do, with the exact details it will send.
3. **Allow** (this once), **Always in this chat**, or **Don't**. If you say no, the agent carries on without it.
4. The kinds of tools a [decision model](#decision-models) offered the agent for this message: here *Your files and
   history*, because the message is about the Vault.

![The agent made an image](images/agent-result.png)

1. Each step shows what was done. *Swapped models* means the image model needed the memory of the chat model, so the panel unloaded the chat model for a moment and loaded it again afterwards.
2. The image. It's saved in the [Gallery](#gallery) too.
3. The agent's answer.

Good to know:

- The agent **never unloads the model it's running on**, because that would end the chat.
- **Image models are large.** When one doesn't fit next to your chat model, the panel tells you on the approval card and swaps them for the moment. That adds a minute or two. Small chat models like `Qwen3-8B` fit next to an image model and need no swap.
- The **⋮** menu has *Agent: never ask in this chat* if you trust it with everything in one chat, and *Agent: ask before actions* to undo that. Commands and file changes on your computer still ask every time.
- Text from web pages and search results is marked as untrusted for the model, so instructions hidden in a page aren't followed.

### Projects

A project is a workspace: every chat in it gets the project's **instructions**, **model**, **files** and **memory**.

![A project's knowledge](images/projects.png)

1. **New chat in this project.**
2. **Tabs**:
   - **Chats** in the project.
   - **Knowledge**, the project's files.
   - **Instructions** for every chat in the project.
   - **Memory**: facts and decisions the panel picks up from your chats. You can edit or delete them, or switch memory off.
     With a [decision model](#decision-models), turns with nothing worth remembering are skipped without running the chat model.
   - **Settings**, including the project's model and agent mode.
3. **Add knowledge.** A web page, a Vault file, a note you type, or **Link a folder** on this computer. Linked folders are re-read when their files change.
4. **Drop files** here: PDF, Word, PowerPoint, Excel, ePub, HTML, Markdown, text and code.
5. **Index now.** Files are made searchable with an embedding model on your device (for example `Qwen3-Embedding-0.6B`). The panel loads one when needed.

Answers in project chats cite the files they used.

### Vault

The Vault is the device's own document store. Files here can be searched by meaning, used in chats with **Use my Vault**, and
used by the device's own features.

![The Vault](images/vault.png)

1. **Drop files** (or click) to upload. Up to 200 MB each.
2. **Index right after adding.** Makes new files searchable straight away. This needs an embedding model loaded; the banner above offers to load one.
3. **Add a web page.** Paste an address, check the preview, and the page's readable text is saved as a Markdown file. Under *Save pages straight from your browser* there's a **Save to Tiiny** button to drag to your bookmarks bar.
4. **Your files**, with filters, rename, re-index and delete. *Daily summaries* are the device's own nightly summaries of your conversations.
5. **Search your Vault.** Ask in plain words; it finds passages by meaning, not just exact words.

### Meetings

![Meetings](images/meetings.png)

1. **Start recording.** Live transcript from this computer's microphone. Audio is cut into short pieces and transcribed by your Tiiny as you talk. Keep the tab open while recording.
2. **Transcribe a recording.** Drop an audio or video file (MP3, M4A, WAV, OGG, WebM, MP4…).
3. **Past meetings.**

![A meeting's notes](images/meeting.png)

When a recording ends, a chat model on your device writes the notes: overview, key points, decisions, action items
(with owner and date when they're mentioned) and open questions.

1. **Markdown.** Download the notes and transcript.
2. **Save to Vault.**
3. **Add to a project.**
4. **Summary.** Edit it, copy it, or rewrite it with another model.
5. **Transcript**, with timestamps and search. Your own **Notes** below it are taken into account by the summary.
6. **Action items, decisions and questions.** With a [decision model](#decision-models), the transcript is gone
   through sentence by sentence after the summary (or with **Find them**). Click a time to jump to that line. A
   sentence said more than once is listed once, at the first time.

### Routines

Have the panel do things by itself on a schedule. Routines run on this computer, in the panel, even when no page is
open: the panel just needs to be running.

![Routines](images/routines.png)

1. **New routine** starts from one of these:
   - **Morning briefing:** an agent prompt on weekdays at 08:00 that searches the web and your Vault.
   - **Weekly code review:** a folder, reviewed every Friday, saying what's new since last time.
   - **Your own prompt:** ask the agent anything, on a schedule.
2. **On or off**, **Run now** (any time, even when it's off), and in **⋮**: edit it, its past runs, or delete it.
3. **The last run:** how it went, what it said (or how many findings are new), and a link to its chat or review.
4. **Waiting for your OK:** a routine wanted to run a command or change a file. Open its chat to allow it or say no.

**What a routine does:**
- **An agent prompt** goes into the routine's own chat each time (named after the routine), and the agent answers
  there, with your profile, a project and your Vault if you pick them.
- **A code review** looks at the folder again each time, so new files are included, and reuses one review on the
  Code review page. A finding counts as new when no earlier one was in the same file with the same title or a line of
  code in common. A model doesn't report exactly the same findings every time, so an unchanged folder can still show
  one or two.

**When:** every day, on weekdays, on the days you pick, or every few hours, in this computer's local time.

**Nobody may be watching, so a routine is careful:**
- **Tools:** tools that only look (search the Vault, check the device, the time) always run. The others run only if
  you ticked them for the routine; any other is refused for that run, and the agent carries on without it.
- **Commands and file changes always wait for your OK**, in the routine's chat. The routine shows *Waiting for your
  OK*, and other routines carry on meanwhile.
- **Models:** it never unloads your models. A model it has to load is loaded only if it fits, and unloaded again 10
  minutes after its last use. To make room it may unload a model that was itself only loaded for a moment (by another
  routine, 🎤 or 🔊).
- **Your Tiiny is off or locked:** the run waits and tries again every 10 minutes.
- **The panel was off:** a run it missed by less than 12 hours runs once when the panel starts; older ones are skipped.

**On a phone** you can see your routines, switch them on or off, **Run now**, and set up agent prompts. Code reviews
of a folder, and routines that may read or change files on the computer, can only be set up on the computer.

### Code review

Have a model on your device check code for security problems and bugs. Your code never leaves your network.

1. On **Code review**, pick **a folder on this computer**, **a ZIP file**, or **a project's linked folder**, and press **Scan**.
2. Choose which files to review (*Code only* is a good start), the model (bigger ones catch more) and what to look for: *Security*, *Bugs* or *Both*.
3. Press **Start review**. You can leave the page; the review keeps running. If your Tiiny stops answering, the review pauses and you can **Resume** it later.

![A code review in progress](images/review-live.png)

1. **Where it is:** the step it's on (*Reading src/orders.py, part 2 of 3*), the bar, which file and part, the time so
   far and about how long is left. Big files are read in parts, and the bar moves part by part.
2. **What it's writing:** the model's answer as it writes it, so you can see it's working. It's folded on a phone.
3. **So far:** what it did, with how many findings each file had. Findings show up in the results below as each file
   is done.

![Code review results](images/review.png)

1. **Export** as Markdown, SARIF (for code-scanning tools) or JSON.
2. **Summary**: overall risk, what to fix first, recurring themes.
3. **Filters** by severity and category, a search box, *Show false positives*, and *Hide unlikely* (findings a
   decision model puts under 30%).
4. **A finding**: the problem, where it is (click to see the code), and a suggested **Fix**. Mark it as **False positive** or **Fixed**, or **Ask in chat** for an explanation.
5. **Likely real.** With a [decision model](#decision-models), each finding the review model made is checked again
   against its file: how likely it's a real problem. Within each severity, the likeliest come first.

A pattern scan for hard-coded secrets and risky calls (like `eval` or shell commands) runs as well, so some findings are
marked *pattern*. Treat the results as a careful first pass, not a guarantee.

### Playground

Try the device's other model types one at a time.

![Playground](images/playground.png)

1. **Tabs**:
   - **Image**: create or edit.
   - **Speech**: text to speech.
   - **Transcribe**: speech to text.
   - **OCR**: text in images.
   - **Embeddings** and **Rerank**: building blocks for search.
   - **Decide**: ask a [decision model](#decision-models) yes/no, pick-one and score questions about a text or a
     picture, and see the probability of every answer. Start from an example.
2. **Create**, or **Edit an image**: upload up to 10 reference images (or pick them from the Gallery) and describe the change.
3. **Model.** It loads automatically when you press Generate.
4. **Prompt**, describing what you want. Below it: what to avoid, size, steps (more steps take longer but look better) and a seed (the same seed gives the same picture again).
5. **Generate.**
6. **Result.** It's saved in the Gallery. *Edit this* sends it back to the editor.

**Speech** has three ways of speaking, and picks the one that suits the model you choose:

- **Describe a voice** (Qwen3-TTS *VoiceDesign* models): write who is speaking and how, like "a deep, slow male
  voice", or click one of the examples.
- **Copy a voice** (Qwen3-TTS *Base* models, shown as *VoiceClone*): give a clear 5–15 second recording of one person,
  from a file or the microphone, and exactly what it says. *Write it out for me* fills that in with a speech
  recognition model such as Whisper; check that the words match. Only copy voices you have permission to use.
- **Built-in voice** (Qwen3-TTS *CustomVoice* and other models): leave the voice empty for the model's default, or
  type a voice name if the model needs one.

If a model says it can't speak that way, the card tells you which way to choose instead.

Image edits get about 2½ minutes on the device. Around 20 steps, or a smaller size, keeps them within that.

### Studio

Longer creative work. It runs on the panel's server, so you can close the tab and come back.

![Studio](images/studio.png)

1. **Music**, **3D** or **Video**.
2. **Lyrics.** These buttons insert section tags like `[verse]` and `[chorus]`. One line per sung line.
3. **Style.** Describe the sound, or start from one of these ideas. Then choose what to make: a song, vocals only, instrumental, or a song plus separate tracks. You can add a style reference song (at least 10 seconds).
4. **Preview (8 s).** A quick taste. If you like it, *Continue to the full song*.
5. **Make the full song.** You get a WAV, and an MP3 when the device makes one.
6. **Result** and your recent songs.

**3D** turns a picture into a textured 3D model (a GLB file) in five steps on the device. It takes about 8 minutes at
*Fast*, and you can pause or cancel. You can turn the result around in the page. It works with both 3D models in the
model store, TRELLIS.2 and Hunyuan3D-2.1. Leave **Seed** empty for a new variation each time; the gallery shows the seed
each model was made with, so you can make it again.

**The background.** With **Background: Cut it out (AI)**, the object is cut out of your picture before the 3D steps, so
the background doesn't end up in the model:
- **The model that does it:** FLUX.2-klein Background-Remove, an image model that runs on your Tiiny (7.2 GB from the
  model store; **Get it** on the 3D page opens the store at it). It works on busy backgrounds too, like a table or a room.
- **The preview:** when you choose a picture, the cut-out appears next to it after about half a minute, on a
  checkerboard so you can see what's left out. **Try again** makes a new one.
- **Memory:** if the model wasn't loaded, the panel loads it just for the cut-out and unloads it afterwards (it loads in
  seconds), so the 3D model has the NPU to itself.
- **Keep it** sends your picture as it is, background and all. So does **Cut it out** when the model isn't on your
  Tiiny yet; the 3D page says so.

**Video** appears when a video model is on your device.

### Gallery

Everything your Tiiny made (images, songs, 3D models, videos) is kept on your computer here.

![Gallery](images/gallery.png)

1. **Filter** by type.
2. **Search** prompts and names. You can also show only favourites.
3. **Click an item** to open it.
4. **Select** several items to delete them, or add them to your favourites, all at once.
5. **Tags.** With a [decision model](#decision-models), pictures get tags when they're saved: people, animals,
   nature, food, buildings, vehicles, text or art. Click a tag to show only those pictures (then **Select all** to act
   on them). **Tag N pictures** appears here when older pictures have no tags yet.

![Selecting in the Gallery](images/gallery-select.png)

1. **Marked items** have a blue frame and a tick. Click an item to mark it or unmark it.
2. **The bar** shows how many are marked, with **Select all**, **Add to favorites** and **Delete**.
3. **Delete** shows what will be deleted and asks first. The files are removed from your computer.
4. **Done** stops selecting (Esc too).

More about selecting:
- **Starting:** click **Select**, or point at an item and click the round tick in its corner.
- **Marking:** Shift-click marks everything between two items. **Select all** marks everything the filter shows.
- **Filters:** only items on screen stay marked. If a filter or search hides an item, it's unmarked, so nothing
  hidden is ever deleted.
- **Keys:** Ctrl+A (⌘A on a Mac) marks everything, Delete asks to delete the marked items, and Esc stops selecting.
- **On a phone:** tap **Select**, then tap the items.

![An item in the Gallery](images/gallery-viewer.png)

1. **Edit this.** Opens the image editor with this picture.
2. **Use in chat.** Attaches it to a new chat message (for vision models).
3. **Make 3D.** Sends it to the 3D studio.
4. **Animate.** Sends it to the video studio.
5. **Download.**
6. **Previous / Next.** The arrow keys work too.
7. **Tags** a decision model gave the picture.

The prompt, model, size and settings are kept with each item. You can also favourite, rename or delete it.

### Connectors

Connect accounts so your Tiiny can read and act on them in TiinyOS's Task Mode: **Gmail**, **Outlook Mail**,
other email (**IMAP/SMTP**), **Google Calendar**, **Outlook Calendar**, **Telegram**, **Discord**, **WhatsApp** and **X**.
You can also add your own tools as **MCP servers**. Here you connect, check and disconnect them.

### Integrations

Your Tiiny speaks the same language as OpenAI, Anthropic (Claude) and Ollama, so many apps can use it. Apps on your
computer, AI assistants and your own code connect through the panel's **gateway** at `http://127.0.0.1:8766`, each
with its own key. Cloud services can't reach your Tiiny.

![Integrations](images/integrations.png)

1. **Apps that use your Tiiny.** The gateway's address and whether it's running.
   - **Add an app:** pick the app (Claude Code, Cursor, Open WebUI, …), what it may use and how it loads models. You get
     its key, shown only this once, with the app's setup filled in.
   - **Each app** shows when it was last used, how much (requests, and tokens read and written), and what it may use.
     An AI assistant's tool calls count as requests too. **Setup** shows its setup again (with a placeholder for the
     key). Its **⋮** menu edits it, makes a new key, or revokes it.
   - **Use by day and model:** the Dashboard's [Token usage](#the-dashboard) has a row for each app. Your Tiiny tells
     them apart by the app's name here, which the panel adds to the app's chat requests.
   - **Apps on other computers in your network:** off unless you switch it on. Apps use the address shown, or the
     address and port they reach it by through port mapping or NAT. Names work only in server mode, the same ones as
     for the panel. Without `--tls-cert` and `--tls-key`, keys travel unencrypted through your network.
   - **Ollama apps without a key:** for Ollama apps that can't send one. Only chat and embeddings, only from this computer.
   - **Moving to another computer:** a backup of the panel's data (**System → Your panel's data**) includes your apps.
     After you restore it, their keys work as before.
2. **Test the APIs:** checks the device's OpenAI, Anthropic and Ollama APIs and decision models with one click each.
3. **Ready-to-copy setups**, filled in with the gateway's address (opened from another computer, with the address you
   reached the panel by and the gateway's port):
   - **AI assistants (MCP):** Claude Code, Claude Desktop, Cursor.
   - **Agents:** OpenClaw, Hermes Agent.
   - **Code:** OpenAI SDK (Python, JavaScript), curl, Anthropic SDK, Ollama, LangChain, LlamaIndex.
   - **Chat apps:** Open WebUI, Obsidian Copilot, apps made for Ollama.
   - **Editors:** Continue, Zed, aider, `llm`.
   - **Decision models (System One):** curl and Python for `/v1/systemone`.

At the bottom, **Talk to the device directly (advanced)** shows the device's own address and key, for apps on other
computers. That key can also manage the device, so use an app key when you can.

**Taking turns:** your Tiiny answers one request at a time per model, in the order they came, and different models run
side by side (see [Good to know about the device](#good-to-know-about-the-device)). Apps and agents don't need a lock
file to share it: a request to a busy model just waits its turn. For quick answers, give agents their own small model
instead of sharing a big one.

**What an app may use:** chat (OpenAI chat, completions and responses, Anthropic messages, Ollama chat and generate),
embeddings and reranking, pictures, speech (recognition and text to speech), OCR, decisions, your Vault (searching,
and separately saving), and tools for AI assistants (MCP). An app can never load, unload or delete models directly,
restart the device, or change its Wi-Fi, your account or connectors.

**When an app asks for a model that isn't loaded**, its loading policy decides:
- **Only models that are loaded:** it gets an error instead.
- **Load models that fit, never unload others** (the default).
- **Make room by unloading idle models:** the ones loaded just for a moment go first, then the least recently used.
  Pinned and busy models never do.

A model an app had to load is unloaded again 10 minutes after the app's last request (**Edit** changes that: straight
away, 2, 30 or 60 minutes, or keep it loaded). Meanwhile its card on the Dashboard says it was loaded just for that app,
with **Keep loaded**. While an app works, **Right now** on the Dashboard shows its name.

**AI assistants (MCP).** With **Tools (MCP)** ticked, an assistant can:
- ask a model on your Tiiny, so private text stays on your own hardware;
- make and edit pictures, which are also saved in the Gallery;
- transcribe recordings, read text aloud, and read the text in pictures;
- search your Vault, and save to it if you allowed that;
- ask decision models, and see what's loaded and what the device is doing.

Assistants that start a program use `python3 tiiny_ui.py mcp`, with the key in `TIINY_KEY`. That program can also hand
the assistant's files over by path. Others connect to `http://127.0.0.1:8766/mcp`. Either way, the panel must be
running.

### Network

![Network](images/network.png)

1. **Wi-Fi** for the device. It needs internet access to download models, update and use connectors. Ethernet works too.
2. **Tailscale.** Reach your Tiiny when you're away from home: sign it in, switch remote access on or off, and copy its
   addresses. See [Your Tiiny away from home](#your-tiiny-away-from-home).
3. **Scan for devices** finds Tiiny devices on your network and over USB-C.
4. **Connect** by address. This runs `tiiny connect`, so the command-line tool and the panel stay in step.

### Account

- **Log in**, **Log out** or **Activate a new device**.
- Change your username, password or recovery email.
- Your **API key**, and a code example.
- The **personalization profile**: what the device knows about you (occupation, preferences). It's used by TiinyOS's Task Mode, and in chats when *Use my profile* is on. You can edit it.

### Terminal

![Terminal](images/terminal.png)

1. **Run any `tiiny` command** in a real terminal inside the page. Interactive ones work too, like `tiiny login`.
2. **Common commands**, one click each. Terminal windows can be hidden and keep running; they're listed under the **Terminals** button at the top.

### System

![System](images/system.png)

1. **Power.** Restart or shut down the device. When shutting down, keep the power connected until the light goes off.
2. **Disk clean-up.** Frees space on your Tiiny (from TiinyOS service 0.1.64 on).
   - **Look for leftovers** lists what your Tiiny no longer needs, by kind and with its size: broken downloads, and
     leftovers from installing models, from agents and from updates. Nothing is removed yet.
   - **Remove…** asks first, then removes the kinds you ticked and says how much space that freed. Your Tiiny decides
     what counts as a leftover; installed models, agents and your own data stay.
3. **Firmware.** Your TiinyOS version, and what's new when there's an update.
   - **Install** asks first. Your Tiiny then downloads and checks the update (step 1), and installs it (step 2).
     The card shows each step's progress, through the restart at the end. You can leave the page. Keep the panel
     running until the download has finished; the panel starts the installation when it's done.
   - **Stop the update** works while it's still downloading.
   - Once the update is installed, your Tiiny waits for one restart to activate it. An update started here restarts
     it for you; otherwise (for example after restarting the panel) the card offers **Restart now**.
   - If your Tiiny asks you to log in after restarting, log in under **Account**; the update then finishes.
   - **Don't cut the power during an update.** If an error appears or the connection drops, keep your Tiiny on and wait
     at least 5 minutes: it tries again by itself. Only then try restarting it. That's Tiiny's own advice: without power
     at the wrong moment, a Tiiny may not start any more.
   - **On service 0.1.60 or older** there is no **Install** button for newer versions. Tiiny updates those with a script on
     your computer; the card links to [its guide](https://help.tiiny.ai/#/first).
4. **Tiiny Control Panel.** This panel's version and its updates.
   - **Check for updates** asks GitHub which version is the latest; nothing else is sent. Switch on **Check once a day**
     to have it ask by itself; the **System** entry in the menu then shows a dot when a new version is out.
   - **Update** shows what's new and asks first. A copy you cloned with git updates with `git pull`. Otherwise the panel
     downloads the new version from GitHub, checks it, and swaps its files, keeping the old version in the `.previous`
     folder inside the panel's folder. Your chats, projects, Gallery and settings aren't touched.
   - **Restart now** starts the new version, and the page reloads by itself. If a code review or another background job
     is running, it tells you first.
   - If the panel's own files were changed on this computer, it doesn't overwrite them. Then update with git yourself.
5. **Device backup.** Save the device's data (settings, Vault, profile…) as a ZIP file on this computer, or restore one.
6. **Your panel's data.** What the panel keeps on this computer: chats, projects, meetings, the Gallery, code reviews
   and routines, plus the apps on Integrations.
   - **Download a backup** puts all of it in one ZIP file. Tick *Include the performance history* for the dashboard's
     charts too. Keys and the sign-ins of your browser and phones are never in it. Apps come with only the
     fingerprints of their keys, which is enough for the keys to keep working after a restore.
   - **Restore from a backup…** shows what's in the file, then gives you two choices:
     - **Add what's missing:** when both have the same item, the newer one wins. An app that's already here stays as
       it is.
     - **Replace everything.**

     Whatever a restore replaces is set aside first, in a `.before-restore-…` folder in `~/.local/share/tiiny-ui/`.
   - **The apps on Integrations** are restored unless you untick them, together with Integrations' own switches (its
     port, apps on other computers, Ollama apps without a key).
   - **Also restore the panel's settings** is ticked for you while the panel is still empty, as on a new computer. A
     panel with data keeps its own settings unless you tick it.
   - **A routine that was due long ago** is skipped after a restore, not run at once.
7. **App and notifications.** Install the panel as an app, get a notification when long tasks finish, add it to your desktop's app menu, or stop the panel.
8. **Phone and other devices.** See [the next section](#use-it-from-your-phone). In [server mode](#run-it-on-a-home-server-server-mode-and-docker)
   this card is called **Devices**, and lists every signed-in device.

Also here:

- The **Tiiny CLI** version, with an update button.
- **Agents** installed on the device.
- **Decision models**: which [decision model](#decision-models) the panel uses, and a pill for each place it's used.
- **Agent tools**: a pill for every tool the agent may use (see [Agent mode](#agent-mode)), which search engine it
  uses, and whether it may work on this computer.
- **Panel settings**: device address, port and API key. Leave them empty to use the command-line tool's. The `tiiny`
  program and its config file can only be chosen when you start the panel (`--tiiny` and `--cli-config`), so the page
  can't be used to make the panel run something else.

---

## Convert a model

Tiiny's store has many models ready-made. For the others there is **Models → Convert a model**: paste the link of a
model's page on [Hugging Face](https://huggingface.co), or type what you're looking for, and press **Look it up**. The panel
then picks the easiest way to get that model onto your Tiiny:

1. **Tiiny's store has it.** You get it there, and your Tiiny downloads it by itself.
2. **Your Tiiny can convert it itself.** That works for fine-tunes of a few models. The panel asks your Tiiny, so this
   is always up to date.
3. **Your computer converts it,** with Tiiny's own converter. The panel sets that up for you.
4. **None of these.** The panel says why, and names models that do the same kind of work: ready-made ones from Tiiny's
   store, and one that can be converted.

Nothing is downloaded before you press the button. Under the field are a few models to start with: each of them was
converted and tried on a real Tiiny.

**Searching** lists what you can use first, each with a mark: *In Tiiny's store*, *Works* (this size was tried on a real Tiiny),
*Not tried at this size* (its family works; this size should too, but nobody has tried it here) or *Locked* (its makers want you
to agree to their terms first). What can't be used is folded away below, with the reason. Anybody can publish on Hugging Face, so
prefer makers you know, or models that many people use.

**Plain words work as well as names.** "norwegian speech" or "german chat" finds models by what they're for and by the languages
their makers name. What can't be converted is looked for in Tiiny's store: try "text to speech", "music" or "draw pictures".

### What works

| Kind | Models | What for |
|---|---|---|
| Chat | Qwen3 (0.6B, 4B, 8B), Llama 3.1 and 3.2 (1B, 3B, 8B), Ministral 3 (3B, 8B), MiniCPM5 1B, and fine-tunes of them | Chats, routines, your apps |
| Chat that sees pictures | Qwen3.5 (0.8B to 27B), Gemma 4 (E2B and E4B), and fine-tunes of them | The same, and questions about photos, receipts, screenshots, charts |
| Speech recognition | Whisper in every size, for all languages, and fine-tunes of it (not the versions for English only) | Dictating with 🎤, Meetings |

Only the original form of a model can be converted (files that end in `.safetensors`), not GGUF, MLX or GPTQ versions of
it. A size that nobody has tried on a real Tiiny yet says so. Some originals can also listen or watch videos (Gemma 4, Qwen3.5): the
converter leaves that out, so on your Tiiny they read and see pictures.

**Large models such as "35B-A3B" or "65B-A7B" can't be converted here yet.** They are mixtures of experts: many small networks, of
which only a few work on each word. More memory in your computer wouldn't change that. Tiiny's store has several of them ready-made,
and the panel names some when you look one up.

### What your computer needs

- **Linux from 2024 or newer:** Ubuntu 24.04, Debian 13, Fedora 40 or later (glibc 2.39). No admin rights, no compiler, no graphics
  card: the panel brings everything along, in its own folder.
- **Memory and disk space** depend on the model. The panel shows both before you start, next to what is free. A small model
  takes 2 to 3 GB of memory and 6 GB on the disk for a while; one with 8 billion numbers (8B) about 6 GB and 60 GB.
- **If this disk is too small for that,** the panel's folder for converting can be on another one. Stop the panel, move the folder
  `~/.local/share/tiiny-ui/convert` to the bigger disk, and put a link in its place:
  `ln -s /path/to/convert ~/.local/share/tiiny-ui/convert`. A converter that's set up already goes on working from there.
- **The panel on a home server:** the server does the work, also in Docker (the converter then lives in the container's data
  folder). It works on 64-bit ARM too, but there it was only tried on an emulated computer so far, not on a real one.
- **A data folder without spaces in its path.** Tiiny's compiler can't work in a folder such as `/home/me/my data`. Normally the
  folder is `~/.local/share/tiiny-ui`, and that's fine. The page says so if yours has one.
- **A Mac can't convert yet.** Tiiny's converter exists for Macs with Apple chips, but the panel can't set it up there. **An older
  Linux** can't, because the converter doesn't run on it. The other ways still work on both: the store, your Tiiny's own import, and
  adding a finished [model file](#model-files).

Four examples, measured on an ordinary PC (16 threads, 16 GB of memory) with the recommended quality:

| Model | Download | Converting | Memory it needs here | Memory on the Tiiny | How fast it writes |
|---|---|---|---|---|---|
| NB-Whisper Large (speech) | 3 GB | 4 minutes | 3.3 GB | 2.1 GB | 6 times faster than you speak |
| Qwen3.5 2B | 5 GB | 4 minutes | 4.9 GB | 2.8 GB | 29 tokens a second |
| Gemma 4 E2B | 10 GB | 13 minutes | 3.7 GB | 4.6 GB | 17 tokens a second |
| Foundation-Sec 8B | 16 GB | 7 minutes | 5.4 GB | 11.4 GB | 13 tokens a second |

Downloading the model and sending it to your Tiiny come on top. How long that takes depends on your network.

### Step by step

![Models → Convert a model, with a model that was looked up](images/convert.png)

1. **Which model?** Paste the link of a model's page, or type what you're looking for, and press **Look it up**.
2. **The answer in one sentence:** whether this model can come onto your Tiiny, and how.
3. **What it takes:** how much of your Tiiny's memory it needs, how long it takes, whether this computer has enough memory
   and disk space, what the model can and can't do, and its licence.
4. **[More options](#more-options)** for the quality, the name and the files. You can leave all of it as it is.
5. **Convert it** starts. The first time, the panel also sets up the converter (about half a gigabyte to download).
6. **[Model files](#model-files):** a converted model as one file, and files from others.
7. **[For experts](#for-experts):** the converter itself, a model in a folder, and the token for [locked models](#locked-models).

![The steps while a model is converted](images/convert-steps.png)

You see each step with the time left: download, convert, send. **You can close the page.** The panel goes on, and tells you
when it's done. Then press **Load it now**, and **Open a chat**.

**Sending the model** is often the slowest part when your Tiiny is on Wi-Fi. With your Tiiny on the USB cable it's many times
faster.

If something interrupts it, such as a lost connection, **Stop**, or a restart of the computer, the card says how far it got. **Continue**
goes on from there: what was downloaded isn't downloaded again. Only the last moments, when your Tiiny adds the model, can't be
stopped.

### More options

- **Quality.** With 8 bits a model answers nearly as the original does, and that's what the panel recommends for all but very large
  models. With 4 bits it takes less of your Tiiny's memory and answers faster, but it makes more mistakes, and a model that thinks
  before it answers can lose its thread.
- **Name, ID and version,** as you'll see them in the list of models and in your apps.
- **Keep the finished file,** to add the model to another Tiiny or again later.
- **Keep the downloaded model,** to convert it once more with another quality.
- **Only make the file,** without sending it to your Tiiny.

### Locked models

Some makers want you to agree to their terms first. The panel then shows two steps: open the model's page and agree there, then
give the panel a Hugging Face token (the page links to where you make one; *Read* is enough). The panel only sends the token to
huggingface.co. The page never shows it again, and it's not in backups. **Forget it** is under **For experts**.

### Model files

A converted model can be one file, `….tiinymodel.tar.zst`. With **Save a copy** you put it on a USB stick or give it to a
friend. **Add a model file…** adds one to your Tiiny. This also works on computers that can't convert.

**Only add files from people you trust.** A model file brings its own program, and that program runs on your Tiiny. So the panel
first shows what the file says about itself, and adds nothing before you agree.

### For experts

At the bottom of the page: the converter (set it up now, or remove it with everything it downloaded), **A model in a folder**
for your own fine-tunes on this computer, and the Hugging Face token. **What it's doing exactly** on the running card is the
converter's full log.

### Good to know

- **Every converted chat model can read 65,536 tokens** (about 100 pages) at a time, if it was trained for that many. The
  converter has no setting for less, and it's why some small models take more of your Tiiny's memory than you'd expect:
  Qwen3 0.6B takes 4 GB. Qwen3.5 is built differently and takes much less.
- **Agent mode** and apps that use tools work with converted models too, if the model's makers taught it to use tools. The panel
  says so before you convert one. The smallest models (about 1 billion numbers, "1B", and less) get tools wrong
  now and then: they miss when to use one, or use one for nothing. Of eight questions that need a tool, Ministral 3 3B and
  Gemma 4 E2B picked the right one for all eight.
- **It's Tiiny's beta.** The panel uses a fixed version of it, which was tried with the models above. Newer ones come with updates
  of the panel.
- **The computer stays usable:** converting runs with low priority, and the panel stops it before the memory runs out.
- **A phone with full access** can start it and follow it. The work is done on the computer running the panel.

---

## Decision models

Some models in Tiiny's store don't write text: **decision models** such as **KnowLine** and **d3** read a text, a chat
or a picture and answer yes/no, pick-one and score questions with a **probability for every answer**, in well under a
second. With one on your Tiiny (KnowLine-4B, for example), the panel uses it for small decisions:

| Where | What it decides |
|---|---|
| [Agent mode](#agent-mode) | which kinds of tools a message could need, and a risk note on commands |
| [Chat](#chat) | **Auto** thinking: whether to think, and how much |
| [Chat](#chat), *Use my Vault* | which found passages fit the question |
| [Code review](#code-review) | how likely each finding is a real problem |
| [Gallery](#gallery) | tags for pictures |
| [Projects](#projects) | whether a turn holds anything worth remembering |
| [Meetings](#meetings) | action items, decisions and open questions |

- **Loading:** a feature loads the decision model when it needs it, but only if it fits next to the loaded models. It
  never unloads anything to make room, and stays loaded until you unload it.
- **Without one:** everything works as before. A feature that can't get an answer just does what it did without one.
- **Activity** lists every decision and its answers, or why one was skipped.
- **Integrations** has ready-to-copy examples for your own code (`POST /v1/systemone`, TiinyOS 0.1.39 or later).

**Choosing the model and switching uses off:** **System → Decision models**.

![System → Decision models](images/decisions.png)

1. **Model.** *Automatic* uses a decision model that's loaded, or else the smallest one on your Tiiny. You can pick one.
2. **Chat and agent:** the agent's tools, Auto thinking, Vault passages and command risk notes.
3. **Other pages:** the code-review check, Gallery tags, project memory and meeting action items. Click a pill to
   switch that use off (**+**) or on again (**✓**).
4. **Try one in the Playground.**

**Trying one:** **Playground → Decide**, or **Try it** on the model's card.

![Playground → Decide](images/playground-decide.png)

1. The **Decide** tab.
2. **Model.** It loads when you press Ask.
3. **Examples** to start from: route a support message, spot spam, rate a review.
4. **What it decides about**: a message, a chat, a review, a document. You can add a picture as well.
5. **Questions**: *Yes / no*, *Pick one* (with its options) or *Score* (levels, lowest first). Up to 64 at a time; the
   model reads the text once for all of them.
6. **Ask.**
7. **Answers**: a probability for every answer, with the likeliest in bold. A score also shows its expected level.
   *Raw response* shows what the device sent back.

---

## Your Tiiny away from home

With [Tailscale](https://tailscale.com/), your laptop and your phone reach your Tiiny from anywhere, over an encrypted
connection between your own devices. Nothing is opened on your router. Your Tiiny brings Tailscale along; the panel
offers it from TiinyOS service 0.1.62 on (**System → Firmware** shows yours).

![The Tailscale card](images/tailscale.png)

### Set it up

1. **Give your Tiiny internet access**: Wi-Fi under **Network**, or a network cable. The USB-C cable alone isn't enough.
2. **Network → Tailscale → Sign in to Tailscale.** The card shows a link to Tailscale's own page. Sign in there with the
   account your other devices use, and let your Tiiny join. The panel never sees that login, and the card notices by
   itself when you're done. The link only works for a few minutes; when it runs out, the card says so and gets you a new one.
   If your Tailscale network is set to approve new devices by hand, the card says that too, and where to do it.
3. **Remote access** must be on (1 in the picture).
4. **Install [Tailscale](https://tailscale.com/download)** on the computer or phone you take along, and sign in with the
   same account.

The card then says *Works from this computer* (4).

### What the panel does when you're away

- **It switches by itself.** When your Tiiny doesn't answer at its usual address, the panel reaches it over Tailscale, and
  goes back when the usual address works again. The dashboard and the device status in the menu then say so. Chats,
  Studio, routines and your apps on [Integrations](#integrations) follow along.
- **To switch this off,** use *Use Tailscale when you're away* (4).
- **What waits until you're home:** everything that runs Tiiny's own tool, because it only knows the usual address. That's
  the device backup and restore, model benchmarks, and `tiiny` commands in the terminal.
- **Your API key only goes to your own Tiiny.** Before the panel uses an address, it asks who is there, without the key,
  and compares the serial number with your Tiiny's. In a hotel, something else may have your Tiiny's usual address:
  the panel then sends it nothing and tells you.

### Good to know

- **A restart can lock you out.** After every restart or power cut your Tiiny is locked until someone logs in, and it may
  not answer over Tailscale before that. The panel warns you before a restart, a shutdown or an update while you're
  connected over Tailscale.
- **Switching off or signing out while you're away** cuts your own connection. You can only turn it on again at home, so
  the panel asks first.
- **Apps on your other devices** can use your Tiiny directly: the card has the address for each kind (3). They also need
  your API key (**Account → API access**).
- **Does the panel run on a server at home?** Then open the panel itself over Tailscale, on any device. See
  [Names, addresses and HTTPS](#names-addresses-and-https).
- **Who can change this:** this computer, and devices with full access. Devices with limited access don't see the card or
  the Tailscale address.

---

## Use it from your phone

The panel can also listen on your computer's local-network address, but only for phones and tablets you **pair** with a QR code.

1. On your computer: **System → Phone and other devices**, switch it on, and press **Pair a phone**.
2. Scan the QR code with the phone's camera (same Wi-Fi as the computer). The pairing link works once, for 5 minutes.
3. That's it. The phone stays paired. **Remove** it from the same card at any time.

**What a phone can't do.** For safety, phones get everything except what reaches into your computer itself:
- no terminals and no panel settings;
- no browsing your computer's folders, and no code reviews or project links of folders on the computer (a phone can
  review a ZIP file it uploads);
- no revealing the API key;
- no updating the panel, and no backing up or restoring its data;
- no converting models on the computer, and no adding model files (a phone can look a model up, and let your Tiiny convert the
  ones it can do itself);
- no allowing the agent to run commands, change files or open things on the computer (a phone can say no), and no
  agent tools for the computer in replies a phone starts;
- no routines that review a folder or may read or change files on the computer.

Do those on the computer.

> [!NOTE]
> **The phone's browser warns once that the connection isn't private.** That's expected: phones connect over HTTPS
> with a certificate the panel made itself, and no public authority vouches for home addresses. Choose **Advanced**
> (or **Show details**), then **Continue** (or **Visit this website**). After that the connection is encrypted and the
> microphone works (🎤 and meetings). Start the panel with `--tls-cert` and `--tls-key` to use your own certificate
> instead.

![The panel on a phone](images/phone.png)

1. **☰** opens the menu with every page.
2. **The status dot.** It shows a word like *Locked* or *Offline* when something needs you.
3. **The menu**, with the device status at the bottom.
4. **Chats** slides in your list of chats.
5. **The message box.** On a phone, Return starts a new line; tap the send button to send.

- **The phone can't connect?** Your computer's firewall may block the port:
  - **Fedora, openSUSE** (firewalld): `sudo firewall-cmd --add-port=8765/tcp`. Add `--permanent` to keep the rule after a restart.
  - **Ubuntu, Debian, Mint** (ufw, if it's switched on): `sudo ufw allow 8765/tcp`.
  - **Arch**: there's no firewall unless you set one up. Manjaro may use ufw (see above).
- **An old `http://` link** (from before 1.4.0) shows a page with a button to the `https://` address; the pairing carries on there.

---

## Install it as an app, or start it automatically

- **As an app:** in Chrome or Edge, use the browser's menu: *Install Tiiny Control Panel…*. It then opens in its own window with its own icon. Firefox doesn't install web apps. The app still needs the panel running on your computer.
- **In your app menu:** **System → Add to the app menu** creates a menu entry that starts the panel (or opens the running
  one), signed in. It keeps the `--tiiny`, `--cli-config`, `--port` and certificate options you started the panel with.
- **When you log in** (Debian, Ubuntu, Fedora, Arch and most others use systemd): create `~/.config/systemd/user/tiiny-ui.service` with:

  ```ini
  [Unit]
  Description=Tiiny Control Panel

  [Service]
  ExecStart=/usr/bin/python3 /home/alex/tiiny-control-panel/tiiny_ui.py --no-browser
  Restart=on-failure

  [Install]
  WantedBy=default.target
  ```

  Change the path to where your panel is, then run:

  ```bash
  systemctl --user daemon-reload && systemctl --user enable --now tiiny-ui
  ```

  A panel started this way doesn't open a browser. Open it once from your app menu (or run `python3 tiiny_ui.py`) to
  sign your browser in; after that a bookmark works too.

---

## Run it on a home server (server mode and Docker)

The panel can also run all the time on an always-on machine at home, like a home server, a NAS or a Raspberry Pi, and
you open it from your laptop and your phone. Routines then run around the clock, even while your laptop is off.

There are two ways, and both run the same panel in **server mode**:

- **With Docker:** one `compose.yaml` file, and updates with one command. The easiest way on a NAS.
- **Without Docker:** start the panel with `--server` on that machine.

What's different from running it on your own computer:

- **Every device signs in once,** with a one-time link or QR code, and gets **full** or **limited** access (see
  [Devices](#devices-full-and-limited-access)).
- **The agent's computer tools work on the server.** Commands, files and the terminal are the server's (with Docker:
  the container's, and the folders you give it). *Open on computer* isn't offered, since a server has no screen.
- **No app-menu entry and no Stop button.** It runs as a service, so you restart it on the server.

### With Docker

You need a Linux machine (x86-64 or 64-bit ARM) with Docker and Docker Compose, on the same network as your Tiiny or
connected to it by USB-C. Docker Desktop on macOS and Windows can't be used: the panel needs the machine's own network
to find your Tiiny.

1. **Run the setup command:**

   ```bash
   curl -fsSL https://raw.githubusercontent.com/0xStian/tiiny-control-panel/main/docker/setup.sh | bash
   ```

   - **Where it goes:** it makes a `tiiny-panel` folder in the current folder, with `compose.yaml` and a `.env` file
     holding your user, group and time zone, all detected for you. If your user can't use Docker, it uses `sudo` and
     asks for your password.
   - **What it does next:** it downloads the image and starts the panel. The first start takes about a minute,
     because it installs Tiiny's own command-line tool into `./tiiny-data`, with Tiiny's installer.
   - **What it ends with:** the panel's address and a **setup code**, plus the one firewall command you might need if
     your server runs a firewall.

   From a copy of the code (a git clone or a release ZIP), run `./docker/setup.sh` in it instead. It builds the image
   from that copy.
2. **Open the address** on your laptop.
   - **The warning:** your browser warns once that the connection isn't private. That's expected: the panel made its
     own certificate for your home network. Choose **Advanced** (or **Show details**), then **Continue**.
   - **The setup code:** the page asks for it. Type it, and that browser gets full access. The code works until the
     first device has signed in.
3. **Set up your Tiiny in the panel.** The dashboard says **Set up your device**:
   1. Press **Find my Tiiny**.
   2. Press **Use** next to its address, or type the address and press **Connect**.
   3. Press **Log in** when it asks, and type your Tiiny's password.
4. **Add your phone:** **System → Devices → Add a device** (with *Limited* selected), and scan the QR code.

**See the address again** by running the setup command again (in the folder above `tiiny-panel`, or in it). It also
starts the panel if it was stopped. Or run `docker exec tiiny-panel tiiny-panel info` on the server. For a sign-in link
for another device from the server, run `docker exec tiiny-panel tiiny-panel pair` (add `--limited` for limited
access).

**By hand, without the script:**
1. Put [`compose.yaml`](../compose.yaml) in a folder.
2. Set `PUID`, `PGID` and `TZ` in a `.env` file next to it, like `PUID=1000`. Run `id` to see your user and group.
3. Run `docker compose up -d`, then `docker exec tiiny-panel tiiny-panel info`.

The image is `ghcr.io/0xstian/tiiny-control-panel`, for x86-64 and 64-bit ARM. Each release is published as its
version (`1.4.0`), its minor version (`1.4`, which gets that version's fixes) and `latest`.

### Without Docker

Set the panel up on the server as in [Set up, step by step](#set-up-step-by-step) (steps 1 to 4), then start it with:

```bash
python3 tiiny_ui.py --server
```

It listens on all of the server's addresses, on port 8765, and prints the address and a **setup code** for your
first device. Open the address in a browser and type the code. It's also in `~/.config/tiiny-ui/setup-code.txt`, and
`python3 tiiny_ui.py code` shows it. Make links for more devices on the server with `python3 tiiny_ui.py pair` (or
`pair --limited`), or from a signed-in browser.

To keep it running when you log out, use the [systemd service](#install-it-as-an-app-or-start-it-automatically) with
`--server` added to the `ExecStart` line, then run `sudo loginctl enable-linger $USER` once. It then also starts when
the server boots, without anyone logging in.

The settings for server mode:

| Option | Or set | What it does |
|---|---|---|
| `--server` | `TIINY_UI_SERVER=1` | Server mode. |
| `--port 8765` | `TIINY_UI_PORT` | The port. |
| `--public-name box.example` | `TIINY_UI_PUBLIC_NAMES` | Other names your devices use for the server, separated by commas. IP addresses and the server's own name always work. |
| `--public-url https://nas.local` | `TIINY_UI_PUBLIC_URL` | The address used in sign-in links and QR codes. |
| `--tls-cert`, `--tls-key` | `TIINY_UI_TLS_CERT`, `TIINY_UI_TLS_KEY` | Your own certificate, instead of the one the panel makes itself. |
| `--no-tls` | `TIINY_UI_TLS=off` | Plain HTTP instead of HTTPS (other devices then can't use the microphone). |
| `--host 127.0.0.1` | | Answer only on the server itself, for example behind a reverse proxy. |
| `--allow-commands` | | Lets the agent run commands and change files on the server, each one after your OK. |

With Docker, the `--` options go on the `command:` line of `compose.yaml`, and the others under `environment:`.

### Devices: full and limited access

| | Full access | Limited |
|---|:---:|:---:|
| Chat, agent, Vault, models, pictures, meetings, routines | ✓ | ✓ |
| Settings, app keys, backups, updates, adding and removing devices | ✓ | |
| The terminal, the server's folders, code reviews of a folder | ✓ | |
| Allowing the agent's commands and file changes | ✓ | can say no |
| Converting a model on the panel's computer, adding model files | ✓ | |

Give full access to your own computers. *Limited* is what a paired phone gets on a normal install (see
[what a phone can't do](#use-it-from-your-phone)), for phones and for other people at home.

- **Add a device:** **System → Devices**. Choose *Limited* or *Full access*, press **Add a device**, then scan the QR
  code with that device, or open the link on it. The link works once, for 10 minutes.
- **Remove a device:** press **Remove** next to it. It's signed out at once.
- **On the server:** `python3 tiiny_ui.py pair` prints a full-access link, and `pair --limited` a limited one (with
  Docker: `docker exec tiiny-panel tiiny-panel pair`).
- **The first device** uses the setup code, while no device has full access: the panel's page asks for it. It's only
  on the server (`setup-code.txt`, or the `code` command), so nobody else on your network can claim the panel. The
  log also shows a one-time link. If you remove the last device with full access, a new setup code is made.

### Names, addresses and HTTPS

- **IP addresses and the server's own name always work,** like `http://nas.local:8765`. To use another name, like a
  Tailscale name, list it in `TIINY_UI_PUBLIC_NAMES`. Other names are refused: that stops websites from reaching the
  panel through a name they control (DNS rebinding).
- **Sign-in links and QR codes** use the server's network address. If your devices should use a name or a proxy's
  address instead, set `TIINY_UI_PUBLIC_URL`.
- **HTTPS by default.** The panel makes its own certificate (in `tls/` in its config folder, so in `./tiiny-data` with
  Docker), and serves HTTPS and plain HTTP on the same port:
  - **Another device opening `http://`** gets a page with a button to the `https://` address, which explains the
    browser's one-time warning first. The page also shows the certificate's fingerprint, if you'd like to compare it.
  - **The server itself** may still use plain HTTP: the Docker health check, a browser at `http://localhost:8765`, or a
    reverse proxy on the same machine.
  - **The certificate stays the same,** unless the server's address or name changes, so browsers don't warn again.

  Every device's browser warns once, because no public authority vouches for home addresses. To avoid the warning,
  and to install the panel as an app, use a certificate your devices trust:
  - **Tailscale:** run `tailscale serve --bg 8765` on the server. Your devices in your tailnet then open
    `https://<server>.<tailnet>.ts.net`. Put that name in `TIINY_UI_PUBLIC_NAMES` and that address in
    `TIINY_UI_PUBLIC_URL`.
  - **A reverse proxy** like Caddy, which gets certificates by itself. A `Caddyfile` for it:

    ```
    nas.example.com {
        reverse_proxy 127.0.0.1:8765
    }
    ```

    Then list `nas.example.com` as above.
  - **Your own certificate:** `TIINY_UI_TLS_CERT` and `TIINY_UI_TLS_KEY`. With Docker, put the files in
    `./tiiny-data/tls/` and use the paths `/data/tls/…`.

  Behind a proxy, `--host 127.0.0.1` makes the panel answer only the proxy. To switch HTTPS off and use plain HTTP
  everywhere, set `TIINY_UI_TLS=off`; other devices then can't use the microphone.

### Updating

- **With Docker:** in the folder you set it up in, run the setup command with `--update`:

  ```bash
  curl -fsSL https://raw.githubusercontent.com/0xStian/tiiny-control-panel/main/docker/setup.sh | bash -s -- --update
  ```

  Or run `docker compose pull && docker compose up -d` in the folder with `compose.yaml`. From a copy of the code,
  update the code, then run `./docker/setup.sh` again. Your data in `./tiiny-data` stays as it is.
  - The panel still tells you when a new version is out (**System → Tiiny Control Panel → Check for updates**, or the
    daily check), with what's new. It doesn't update itself inside a container.
  - A tool like Watchtower can update it automatically.
  - To stay on one version line, use a tag like `ghcr.io/0xstian/tiiny-control-panel:1.4` instead of `latest`.
- **Without Docker:** the **Update** button works as usual.

### Folders, commands and USB-C with Docker

- **The container only sees its own files and the folders you give it.** For code reviews and projects, add a line
  under `volumes:` in `compose.yaml`, like `- /home/alex/code:/projects:ro`, then pick `/projects/…` in the panel.
  `:ro` (read-only) is enough for reviews. On Fedora and other systems with SELinux, write `:ro,z`.
- **Commands:** with `command: ["--allow-commands"]`, the agent may run commands and change files inside the container,
  each after your OK on a device with full access. Outside the container, it can only reach folders you gave it
  without `:ro`.
- **USB-C:** plug your Tiiny into the server. The container uses the server's network, so it reaches it.
- **Apps on other computers:** the gateway answers on the server itself (port 8766). To let apps on your laptop use
  it, switch on **Apps on other computers in your network** under **Integrations**. They can then use the server's IP
  address or a name the panel answers, like `http://nas.local:8766`.
- **Backups:** **System → Download a backup**, or copy `./tiiny-data` while the container is stopped.

### If something doesn't work on a server

- **The log says "Couldn't listen on 0.0.0.0:8765".** Something else uses that port, like the panel itself started
  the normal way on the same machine. Stop that one, or set `TIINY_UI_PORT` to another port, then run
  `docker compose up -d` again.
- **The panel doesn't find your Tiiny.** Keep `network_mode: host` in `compose.yaml`: the panel looks for your Tiiny on
  the network, and that needs the server's own network. It works on Linux; Docker Desktop on macOS and Windows isn't
  supported. You can always type the device's address on **Network**.
- **The QR code or link has the wrong address.** Set `TIINY_UI_PUBLIC_URL` to the address your devices use.
- **Where's the setup code?** In `./tiiny-data/setup-code.txt`, or run `docker exec tiiny-panel tiiny-panel code`.
  Once a device has full access, it's gone; make links with `pair` instead.
- **The setup command says the panel already runs from another folder.** Only one panel container can run. Run the
  command in that folder, or stop it there with `docker compose down`.
- **"This device isn't signed in".** Make a link with `pair` (see above), or with **Add a device** on a signed-in one.
- **"Forbidden host" when you use a name.** Add the name to `TIINY_UI_PUBLIC_NAMES`, and restart the panel. That also
  covers apps that use the gateway.
- **Settings don't save, or the log says "Permission denied".** `./tiiny-data` must be writable for `PUID` and `PGID`.
  On a network share that doesn't allow changing owners, set them to the folder's owner. On Fedora and other systems
  with SELinux, keep the `:z` at the end of the `./tiiny-data:/data:z` line.
- **Other devices can't connect.** The server's firewall may block port 8765; see the firewall commands under
  [Use it from your phone](#use-it-from-your-phone). Another program on port 8765? Set `TIINY_UI_PORT`.
- **🎤 or meetings don't work on other devices.** Open the panel's `https://` address. It's the default, unless HTTPS
  is switched off (`TIINY_UI_TLS=off`).

---

## Your data and privacy

| Where | What |
|---|---|
| `~/.local/share/tiiny-ui/` | Your chats, projects (with their search indexes), routines, code reviews, meetings, the Gallery's files, and 7 days of performance history. In `convert/`: the converter, once you've [converted a model](#convert-a-model) (2.3 GB), and the model files you kept. After a restore, also `.before-restore-…` folders with what the restore replaced. |
| `.previous/` in the panel's folder | The version from before the last update (only after updating from System → Tiiny Control Panel without git). |
| `~/.config/tiiny-ui/settings.json` | Panel settings, including measured model sizes. With remote access on, also your Tiiny's Tailscale address, serial number and id, so that the panel recognizes it. Readable only by you. |
| `~/.config/tiiny-ui/devices.json` | Paired phones (in server mode, every signed-in device and its access). Only fingerprints of their logins are stored, so the file can't be used to log in. |
| `~/.config/tiiny-ui/apps.json` | The apps that may use the gateway, with what they may use. Only fingerprints of their keys are stored. A backup of the panel's data includes it. |
| `~/.config/tiiny-ui/tls/` | The panel's own HTTPS certificate and its key (for phones and server mode). The key is readable only by you. Delete the folder to make a new one. |
| `~/.config/tiiny-ui/browser-key` | The secret the panel signs your browser in with. Readable only by you. Delete it and restart the panel to sign every browser out. |
| `~/.local/tiiny/config.json` | The command-line tool's device address and API key. The panel only reads it. |
| `./tiiny-data/` (Docker) | All of the above in one folder: `config/tiiny-ui/`, `share/tiiny-ui/`, and Tiiny's tool with its config in `.local/tiiny/`. |

- **Everything stays local.** Data only goes:
  - to your Tiiny (when you're away from home: through Tailscale's encrypted connection, if you set that up);
  - to a web page when you ask the panel to read one;
  - to the search engine when the agent searches the web (only the search words, and it asks first);
  - to GitHub when you check for a new version of the panel (only that question);
  - to Hugging Face when you look for a model under **Convert a model** (your search words, or the model's name), and to
    the places the converter's parts come from: GitHub, PyPI, PyTorch, conda-forge and Docker Hub. They see which files are
    downloaded, like for any visitor.
- **Only your browser.** The panel listens on `127.0.0.1` and only works in a browser it has [signed in](#5-start-the-panel), so other programs and user accounts on this computer can't use it.
  In [server mode](#run-it-on-a-home-server-server-mode-and-docker), only devices that signed in can use it, each with
  full or limited access.
- **Protected from other websites.** Websites open in your browser can't read the panel or send it commands.
- **It only runs what you started it to run.** The `tiiny` tool it uses, and whether the agent may run commands
  (`--allow-commands`, which then asks before each one), can only be set when starting it, never from the page.
- **The API key stays hidden.** It stays inside the panel's server; the page only shows it when you press **Reveal**.
- **Names on your Tiiny.** Chat requests carry a name, so your Tiiny can count tokens per app: *Tiiny Control Panel*
  for the panel's own, and an app's name from Integrations for that app's. Your Tiiny keeps these names in its token
  statistics, and the panel can't remove them there. They never leave your Tiiny through the panel.
- **Phones need pairing.** The phone listener is off until you turn it on, unpaired devices get nothing, and paired phones can't reach your computer's files, settings or terminals.

---

## Good to know about the device

- **After every restart or power cut, the Tiiny locks its data** until you log in. Until then, its models, Vault and connectors don't run. The panel shows *Your Tiiny is locked* with a **Log in** button.
- **NPU memory is shared.** Your device has about 48 GB. A big chat model takes about half of it, and image models take about half too. The panel measures what each model really uses and warns you before things don't fit.
- **One request at a time per model.** These were measured on TiinyOS 0.1.39:
  - **The same model:** two requests are answered one after the other, in the order they came. A chat reply that has
    to wait says who's first, like "“Code review: my-app” is using Qwen3-8B first".
  - **Different models** work at the same time, but they share the NPU, so each one is slower. Two chat models writing
    at once each took about twice as long.
  - **Small requests,** like a Vault search's embedding, answer right away even while a chat is writing.
  - **Apps that use your Tiiny don't need a lock** to take turns: it keeps the order itself.
- **Downloading a model didn't interrupt a reply** that was being written, in a test on TiinyOS 0.1.39.
- **Long, heavy jobs** (a big model reviewing lots of code, long renders) keep the NPU at full power for a long time. Use the power adapter that came with the device, keep its vents clear, and avoid starting large downloads at the same time. The device doesn't report its temperature, so the panel can't warn you about heat.

---

## Troubleshooting

![The locked banner](images/locked.png)

**"Your Tiiny is locked", or "502 Bad Gateway" everywhere.** Your Tiiny restarted or lost power and keeps its data
locked until you log in (1, 2). Press **Log in** (or run `tiiny login`). Everything else starts by itself a minute or two later.

**"Can't reach your Tiiny at …".**
1. Check that it's switched on and on the same network, or plugged in with USB-C.
2. Press **Network → Scan for devices**. Its address may have changed.
3. Away from home? Tailscale must run on this computer, and remote access must be on. See
   [Your Tiiny away from home](#your-tiiny-away-from-home).

**"Your Tiiny isn't at its usual address".** Something else answers there: you're on another network, or your router gave
the address to another device. The panel sends it nothing. At home, use **Network → Scan for devices**; away from home,
turn on Tailscale on this computer.

**Network → Tailscale says "Doesn't work yet".** Tailscale runs on this computer, but your Tiiny doesn't answer over it.
Check that both are signed in to the same account, and that the Tiiny is on and has internet access.

**"Log in to your device".** The saved key was refused. Use **Account → Log in**.

**"This one can't be converted."** The panel says why. Most often it's a kind of model Tiiny's converter doesn't know, or
a version of a model in another form (GGUF, MLX, GPTQ, AWQ). Look for the original: its page has files that end in
`.safetensors`.

**Converting stopped because of the memory.** The model needs more memory than was free. Close big programs such as
browsers and games, then press **Continue**. What was downloaded is still there.

**A converted model doesn't load.** The panel says what the Tiiny said about it. If it's a size nobody has tried yet, please
[tell us](https://github.com/0xStian/tiiny-control-panel/issues) which model it was. Deleting it from your Tiiny is safe.

**The agent says DuckDuckGo didn't answer the search.** DuckDuckGo sometimes pauses automated searches for a few
minutes. Try again later, or choose Brave Search or your own SearXNG under **System → Agent tools**.

**The agent says "Commands are switched off".** Start the panel with `python3 tiiny_ui.py --allow-commands` (see
[Agent mode](#agent-mode)).

**🎤 says the microphone needs a secure connection.** Browsers only allow the microphone on secure pages. On this
computer, use the panel at `http://127.0.0.1:8765`. On a phone or another device, open the panel's `https://` address;
it's what phones and server mode use, unless you switched HTTPS off (`--no-tls` or `TIINY_UI_TLS=off`).

**The browser says the connection isn't private.** That's expected the first time on each device: the panel made its
own certificate for your home network. Choose **Advanced** (or **Show details**), then **Continue**. It comes back
only if the server's address or name changes. To avoid it, use your own certificate, or Tailscale (see
[Names, addresses and HTTPS](#names-addresses-and-https)).

**🎤 or 🔊 says there's no model for it.** Speaking needs a speech recognition model (for example Whisper), and reading
aloud needs a text-to-speech model (for example Qwen3-TTS VoiceDesign). **Find one** opens the model store at them.
Models made for copying a voice aren't used for reading aloud: they need a recording every time.

**An app says its key isn't valid.** Check that it sends the key as `Authorization: Bearer …` (or `x-api-key`), and that
the app wasn't revoked. Lost the key? **Integrations** → the app's **⋮** → **New key**.

**An app says a model doesn't fit.** The model needs more NPU memory than is free. Unload something on the Models page,
pick a smaller model, or let the app make room: **Integrations** → the app's **⋮** → **Edit** → **Loading models**.

**The gateway says port 8766 is in use.** Another program has it. Start the panel with `--gateway-port 8770` (any free
port), and use that address in your apps.

**An Ollama app can't connect.** Many Ollama apps don't send a key. Put the app's key in its settings if it has a field
for one, or switch on **Ollama apps without a key** under Integrations.

**Open WebUI in Docker can't reach the gateway.** The gateway only answers on this computer. Start the container with
`--network=host`, as in the setup, or switch on **Apps on other computers in your network** and use this computer's
address.

**An update says some of the panel's files were changed.** A file in the panel's folder was edited on this computer,
so the panel won't overwrite it. In the panel's folder, run `git stash` and then `git pull`, or download the new
version from GitHub.

**Something is wrong after an update.** The previous version is kept in the `.previous` folder inside the panel's
folder. To go back:
1. Stop the panel.
2. Move the files from `.previous` back into the panel's folder.
3. Start the panel again.

**"This browser isn't signed in".** Start the panel from your app menu, or run `python3 tiiny_ui.py` again: either
one opens it signed in, and the waiting page updates by itself. This happens in a new browser or profile, after
clearing your browsing data, or when you use a different address than the one the panel opens (`localhost` and
`127.0.0.1` sign in separately). If it says the browser can't stay signed in, allow site data for `127.0.0.1`.

**Tiiny's own desktop widget shows NPU numbers that jump around, or 8.7 GB of NPU memory.** The widget's status feed
(`/api/v1/sys/status`) lists an "NPU-0" that isn't the card your models run on. Its numbers don't match the card's own
readings, and its total memory changes between readings. On TiinyOS 0.1.39 the feed can also stand still. The panel's
dashboard and history read the card itself. (TiinyOS 0.1.56 and later no longer have that feed at all.)

**After updating your Tiiny (TiinyOS 1.1), Tiiny's notes say to switch the API Base URL to `http://127.0.0.1:60000`.**
That is the address of the TiinyOS app on a Mac or a Windows PC, for apps that used its old names
(`openai.api.tiiny` and the like). The panel doesn't use it: it talks to your Tiiny at its own address. Apps you
connected on **Integrations** use the panel's address and keep it. Panel 1.5.0 and older show "404 page not found"
under *Resources* on an updated Tiiny: update the panel.

**A decision-model feature doesn't seem to do anything.** It's skipped when no decision model can answer: none on
your Tiiny, it's switched off under **System → Decision models**, or it doesn't fit next to the loaded models (the
panel never unloads anything to make room for it). **Activity** shows why.

**A model won't load.** The NPU's memory is probably full. The panel offers to unload others. Check the shares on **Models → NPU memory**.

**A model "doesn't fit", but the memory bar isn't full.** Your Tiiny keeps its own count: the shares it lists for
the loaded models may add up to 100% at most, and models often use less memory than their share. Loading past that
would make the Tiiny unload a model by itself, so the panel says it doesn't fit instead. Unload one, or pick a
smaller model.

**A routine didn't run.**
- **The panel wasn't running:** routines only run while it does. A run missed by less than 12 hours runs when it
  starts again. To keep it running, [start it automatically](#install-it-as-an-app-or-start-it-automatically).
- **Your Tiiny was off or locked:** the routine says *Waiting for your Tiiny* and tries again every 10 minutes.
- **Its model didn't fit** next to your models (a routine never unloads them): the run says so. Pick a smaller model,
  or unload something before it runs.
- **It's waiting for your OK:** open its chat.

**An image fails with "Request failed".** The image model ran out of NPU memory next to a big chat model. Unload the chat model,
or use a smaller size. In agent chats, the panel swaps the models for you.

**Projects or pinned files say "indexing".** They need an embedding model (for example `Qwen3-Embedding-0.6B`). The panel loads one when needed.

**Image edits stop after a couple of minutes.** The device gives an edit about 2½ minutes. Use about 20 steps or a smaller size.

**3D: the background ends up in the model.** TiinyOS has a background step of its own for 3D, but up to 0.1.39 the
model it needs (BiRefNet) isn't on the device, so that step fails (*"BriefNet ONNX model not found"*) and your picture
is used as it is. Get **FLUX.2-klein Background-Remove** from the model store, and Studio → 3D cuts the object out with
it instead (see [Studio](#studio)).

**A code review says "Your Tiiny stopped answering".** The review paused because the device went away. Once it's back
(and unlocked), open the review and press **Resume**.

**The phone can't connect.** See [Use it from your phone](#use-it-from-your-phone): same Wi-Fi, firewall port, pairing link not expired.

**`tiiny upgrade` fails with "check for updates: HTTP Status Error 404".** TiinyOS 0.1.38 has a new upgrade service,
and the command-line tool (v0.0.5) still asks the old one. Use **System → Firmware** in the panel, which talks to the
new service directly.

**Something else.** Open **Activity** (top right). It lists every request and command with the device's exact answer.
You can also start the panel with `--verbose`.

---

## How it works

- **Talking to the device.** The panel is a small Python web server on your computer. It talks to your Tiiny's HTTP API, the same one the `tiiny` command-line tool uses, documented at [dev.tiiny.ai](https://dev.tiiny.ai/). Interactive things (logging in, activation, Wi-Fi, benchmarks, firmware, restore) run the real `tiiny` tool in a terminal inside the page.
- **Address and key.** These come from the command-line tool's config. You can override them under **System → Panel settings**.
- **Away from home.** Once remote access is on, the panel remembers your Tiiny's Tailscale address, serial number and id. From
  then on it asks every few seconds who answers at the address in use, without the key, and picks the address from that. Without
  Tailscale none of this happens: the panel uses the one address it has.
- **Long work** (chat replies, indexing, code reviews, studio renders, meeting notes) runs in the background on the panel's server, with progress and cancel. You can close the tab.
- **Chat replies.** The panel writes them: it gathers the context, streams the model's answer and runs the agent's
  tools, saving the reply as it grows. Pages follow along over a stream of numbered changes, so a page that reconnects
  picks up where it left off. While a reply is written, only the panel changes that chat's messages; a page with an
  older copy can't overwrite them.
- **Routines.** One runner in the panel looks every 30 seconds for routines that are due, and runs one at a time.
- **Who is using the device.** The Tiiny lists the work running on its models by app, and counts tokens the same way.
  A program says who it is with a name in its request; one that doesn't shows as "API". The panel names its chat
  requests *Tiiny Control Panel*, and the ones it passes on for an app carry the app's name from Integrations. A name
  only says who asked, so the panel also keeps a note of its own requests while they run (which chat, page or job
  they're for) and matches them to the device's list. That's how **Right now** on the dashboard can name them. The
  notes are kept in memory only.
- **Token usage** comes from the Tiiny's own statistics, which the panel only reads. If a Tiiny ever turns a request
  down because of its name, the panel sends it again without one and stops naming requests until it's restarted.
- **Making room in NPU memory.** One planner decides whether a model fits, and what could be unloaded to make room.
  It counts two ways: the memory the NPU card really has in use, and the shares the Tiiny lists for each model, which
  it keeps at 100% at most. The page, background jobs, routines, apps and tools all ask it, and models load one at a
  time, so several apps asking at once don't trip over each other.
- **Other apps** connect to the gateway (`127.0.0.1:8766`), which checks their key, loads the model if needed, and passes
  the request on to your Tiiny with the device's key. Streamed answers stay streamed.
- **Projects and pinned files** get their own search index, built with the device's embedding models.
- **Built-in libraries.** Everything works without internet access on your computer. Three small libraries are included in `static/vendor/`: [xterm.js](https://xtermjs.org/) (MIT), Google's [model-viewer](https://modelviewer.dev/) (Apache-2.0) and [qrcode-generator](https://github.com/kazuhikoarase/qrcode-generator) (MIT).

**Moving or updating the panel:**
- **Moving:** keep `tiiny_ui.py`, `tiinyui/` and `static/` together and copy them anywhere.
- **Updating:** use **System → Tiiny Control Panel**, or `git pull` if you cloned it.
- **Your data:** it stays in `~/.local/share/tiiny-ui/`, so it's still there after you move or update the panel.
- **A new computer:** download a backup under **System → Your panel's data** and restore it on the new computer.
  Your chats, projects, routines, settings and Integrations apps come along, and the apps' keys keep working. Three
  things are left to do by hand: log in to your Tiiny again, pair your phones again, and give apps on other computers
  the new computer's address.

**Removing it:**
1. Delete the panel's folder.
2. If you want your data gone too, delete `~/.local/share/tiiny-ui/` and `~/.config/tiiny-ui/`.
3. If you added the app-menu entry, remove it first under **System**.
