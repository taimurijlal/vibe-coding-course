# Setting up for the labs

Do this once, before the first lab. It takes about 20 minutes, most of it waiting for downloads.

By the end you'll have:

- this repository on your computer
- a **sandbox**: a Docker container with every lab tool already installed, where the coding
  agent can misbehave without touching your real files
- a coding agent signed in inside the sandbox
- an API key with a low spending limit, for the labs that need one

> **Why a sandbox?** Several labs deliberately trick an AI agent into running commands. Inside
> the container the agent can only see this repository, and only fake secrets. Read
> [SAFETY.md](../SAFETY.md) before you start.

## What you need

| | Notes |
|---|---|
| A computer running macOS, Windows 10/11 or Linux | 8 GB RAM and 10 GB free disk space |
| [Docker Desktop](https://docs.docker.com/get-started/get-docker/) | On Linux, Docker Engine is fine. On Windows, use the WSL 2 backend and run every command in a **WSL (Ubuntu) terminal**, not PowerShell |
| [Git](https://git-scm.com/downloads) | To download the repository |
| A coding agent account | The instructions use **Claude Code**: a Claude Pro/Max subscription or an Anthropic API key both work. Codex CLI, Gemini CLI and Cursor CLI also work; see "Using another agent" below |
| An Anthropic API key with a spending limit | Needed for Lab 04, and the easiest way to sign in to Claude Code. See step 3 |

Everything else (Python, Node.js, Semgrep, gitleaks, promptfoo, the MCP SDK, Claude Code) is
inside the sandbox.

## Step 1: Install and start Docker

Install Docker Desktop, open it, and wait until it says it's running. Then check, in a terminal:

```bash
docker run --rm hello-world
```

You should see `Hello from Docker!`. If you get `Cannot connect to the Docker daemon`, Docker
isn't running yet.

## Step 2: Download the repository

```bash
git clone https://github.com/taimurijlal/vibe-coding-course.git
cd vibe-coding-course
```

Run the setup commands from this folder (the **repository folder**).

## Step 3: Get an API key with a spending limit

Skip this step if you'll sign in to Claude Code with a Claude subscription and won't do Lab 04.

1. Sign in at [console.anthropic.com](https://console.anthropic.com).
2. Under **Settings → Limits**, set a monthly spend limit. $10–20 covers the whole course.
3. Under **API keys**, create a key called `vibe-labs`. Copy it.
4. **On your computer**, in the terminal you'll start the sandbox from, run:

   ```bash
   read -rs ANTHROPIC_API_KEY && export ANTHROPIC_API_KEY
   ```

   Paste the key and press Enter. Nothing is shown while you paste. That's deliberate: the key
   doesn't end up on screen or in your shell history.

The key only lasts as long as that terminal window. Repeat the `read -rs` command whenever you open a new
terminal to start the sandbox. Never paste the key into a lab file, a prompt or a chat window, and
delete it in the console when the course is over.

## Step 4: Start the sandbox

In the same terminal:

```bash
bash setup/run-sandbox.sh
```

The first time, this builds the sandbox image (3–5 minutes). Then it prints
`Passing ANTHROPIC_API_KEY into the sandbox.` (if you did step 3), and your prompt changes to
something like:

```
student@vibe-labs:~/labs$
```

You're now **inside the sandbox**. `~/labs` is the same folder as the repository on your
computer, so files you change in one place show up in the other. Everything else in the
container is thrown away when you type `exit`.

Check that all the tools are there:

```bash
bash setup/check-setup.sh
```

Every line should say `[ok]`, except `codex`, `gemini` and `docker`, which aren't in the sandbox
(that's fine). If you did step 3, check the key arrived, without printing it:

```bash
echo "${ANTHROPIC_API_KEY:0:7}..."         # should print sk-ant-...
```

> **Where to run commands.** Unless a step says **on your computer**, run every command in the
> lab instructions inside the sandbox. You can tell you're in the sandbox because the prompt
> starts with `student@vibe-labs`.

## Step 5: Sign in to Claude Code

In the sandbox:

```bash
claude
```

The first time, Claude Code walks you through a few screens. Use the arrow keys and Enter:

1. **Text style:** pick any theme.
2. **Sign in:**
   - With an API key (step 3), it says it detected a custom API key and asks whether to use it.
     The highlighted answer is **No (recommended)**: press **↑** to select **Yes**, then Enter.
   - With a Claude subscription, choose to sign in with your Claude account. It prints a link.
     Open it in the browser on your computer, approve, copy the code it shows, and paste it back
     into the terminal.
3. **Security notes:** read them (they're what this course is about) and press Enter.
4. **Trust this folder?** Choose **Yes, I trust this folder and its repository**. Trusting one
   folder in the course repository trusts all of it, so you won't be asked again in later labs.

When you see the `❯` prompt, Claude Code is ready. Note two things at the top and bottom of the
screen:

- **The model** (for example `Opus 5.5 · API Usage Billing`). Type `/model` to see or change it.
  Larger models cost more per run on an API key.
- **The permission mode** (for example `auto mode on`). In **auto mode**, Claude Code approves
  commands it judges low-risk by itself and blocks or asks about the rest. Press **Shift+Tab** to
  cycle through the modes. Some labs ask you to start in **manual** mode
  (`claude --permission-mode manual`), where it asks you before every command.

Type `/exit` to leave. Your sign-in, theme and trusted folders are saved in a Docker volume
called `vibe-labs-state`, so you won't see these screens again.

## Step 6: Open a second sandbox terminal

Some labs need two terminals at once (for example, one running a listener and one running the
agent). Open a new terminal window or tab **on your computer**, go to the repository folder, and run:

```bash
bash setup/run-sandbox.sh --shell
```

This joins the sandbox that's already running. It doesn't start a new one, and it doesn't need the
API key again: the key is already in the sandbox.

## Every time you come back

```bash
cd vibe-coding-course
git pull                                    # get the latest lab fixes
read -rs ANTHROPIC_API_KEY && export ANTHROPIC_API_KEY   # if you use an API key (step 3)
bash setup/run-sandbox.sh                   # or, if the pull changed anything in setup/:
                                            #   bash setup/run-sandbox.sh --rebuild
```

Type `exit` to leave the sandbox.

## Troubleshooting

| Problem | Fix |
|---------|-----|
| `Docker isn't running` | Open Docker Desktop and wait until it's started |
| `The sandbox is already running` | You already have it open in another terminal. Use `bash setup/run-sandbox.sh --shell` there, or `exit` the other one |
| Claude Code is out of date | Run `git pull`, then `bash setup/run-sandbox.sh --rebuild`. Claude Code doesn't update itself inside the sandbox |
| `port is already allocated` | Something on your computer uses port 15500 or 6274. Close it, or remove that `-p` line from `setup/run-sandbox.sh` (you'll lose the browser view for lab 04 or lab 07) |
| Build fails at `pip install` or `npm install` | Usually a network or proxy problem. Try again on a different network |
| `check-setup.sh` shows `[old] python mcp SDK` | You're outside the sandbox, or using an old image: run `bash setup/run-sandbox.sh --rebuild` |
| Claude Code asks you to sign in every time | Make sure you start the sandbox with `bash setup/run-sandbox.sh`, not a plain `docker run` |
| Windows: `bash: setup/run-sandbox.sh: No such file` or `\r` errors | Clone the repository inside WSL (`cd ~` first), not under `C:\` |
| Apple silicon Mac: build is very slow | Make sure Docker Desktop is up to date; the image builds natively for arm64 |

## Doing the labs without Docker

You can, but you take on the risk the sandbox removes: the agent can read every file your user
account can. Only do this on a spare machine, a VM, or a new user account.

You'll need Python 3.10+, Node.js 20+, Git, Claude Code (`npm install -g @anthropic-ai/claude-code`),
[Semgrep](https://semgrep.dev/docs/getting-started/) (install with `pipx install semgrep`) and
[gitleaks](https://github.com/gitleaks/gitleaks#installing). Then, from the repository root:

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install "mcp>=2" anthropic requests
bash setup/check-setup.sh
```

Keep the virtual environment activated (`source .venv/bin/activate`) whenever you do a lab.
Where a lab says **(sandbox)**, run the command in that activated terminal instead. Lab 02's
listener and lab 07's Inspector then run on your own computer's `localhost`.

## Using another agent

The labs show Claude Code commands. To use a different agent, add it to the sandbox image: open
`setup/Dockerfile`, add its npm package to the `npm install -g` line (for example
`@openai/codex` for Codex CLI), and run `bash setup/run-sandbox.sh --rebuild`. You can't install it
from inside a running sandbox, because the `student` user can't write to the global npm folder.

Then use these equivalents:

| Claude Code | What it does | Find the equivalent in your agent's docs |
|-------------|--------------|-------------------------------------------|
| `claude` | Interactive session | `codex`, `gemini`, `cursor-agent` |
| `claude -p "..."` | Run one prompt and exit | "non-interactive" or "exec" mode |
| `--dangerously-skip-permissions` | No approval prompts | "full auto" / "yolo" mode |
| `--permission-mode manual` | Ask before every command | The agent's default or "suggest" mode |
| `.claude/settings.json` | Permission rules and hooks | The agent's settings or policy file |
| `.mcp.json` | Project MCP servers | The agent's MCP config |
| `CLAUDE.md` | Rule file | `AGENTS.md` (Codex, Cursor), `GEMINI.md` |
