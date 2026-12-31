# When something is wrong

Begin with this. It says what is wrong and what helps, changes nothing and asks no model:

```sh
assemblome doctor
```

On Windows it is `.\assemblome.exe doctor`, in the folder where the program is.

## It doesn't start

| You read | What helps |
|---|---|
| `command not found: assemblome` | See [below](#command-not-found) |
| `assemblome` "is not recognized" (Windows) | Type `.\assemblome.exe` in the folder where the file is. More: [Windows](windows.md#the-next-time) |
| "Windows protected your PC" | *More info*, then *Run anyway*. More: [Windows](windows.md#start-it) |
| "cannot be opened because the developer cannot be verified", or "Apple could not verify" (Mac) | The file came with a browser. See [below](#a-mac-doesnt-open-the-file) |
| "A safe connection needs OpenSSL" (Linux) | `sudo apt update && sudo apt install openssl ca-certificates`, or `sudo dnf install openssl ca-certificates`. Then start again and write something. More: [Linux](linux.md#if-it-doesnt-start) |
| "not found", although the file is there (Linux) | Alpine and others with musl: it doesn't run there |
| "Failed to open the file assemblome.exe: Permission denied" (Windows), when you paste the install lines | It still runs. `/quit` there, then paste them again |
| "killed" (Mac) or "Text file busy" (Linux), when you paste the install lines | It still runs from that file. `/quit` there, then paste them again |
| Somebody already lives here, or is awake | It runs in another window or as a service. `assemblome quit` ends it |

## Command not found

Open a new terminal first: the line that you allowed at the first start counts only there. If that doesn't help, look for the program here, on a Mac or on Linux:

```sh
~/.assemblome/program/assemblome
```

To have it found in every new terminal, type the line for your shell **once**, then open a new terminal. `echo $SHELL` says which one you have.

```sh
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.zshrc     # zsh, as on a Mac
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc    # bash on Linux
echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bash_profile    # bash on a Mac
fish_add_path ~/.local/bin                                  # fish
```

If `~/.assemblome/program/assemblome` isn't there either, nothing has been put in place yet. That is so when you said no to the question at the first start, or when it didn't come because a key was there already, in the environment or in a file `.env`. Then paste [the lines for an update](update-and-leave.md#update): the word `install` at their end makes up for it.

## A Mac doesn't open the file

This happens only when you downloaded it with a browser. Choose *Cancel* or *Done*, not the Trash. In the folder with the file, with `x86_64` in place of `arm64` on an Intel Mac:

```sh
chmod +x assemblome-macos-arm64
xattr -d com.apple.quarantine assemblome-macos-arm64
./assemblome-macos-arm64
```

The [install lines](../README.md#install-mac-or-linux) avoid this.

## It starts, but there is no answer

| What you see | What helps |
|---|---|
| The key isn't taken | `/auth set anthropic` and a new key. For the others: `openai-responses`, `gemini`, `openrouter` |
| Something about payment or credit | Look at your account at the company. A new account mostly has to buy credit first |
| Too many requests, or the server is busy | Wait. assemblome tries again by itself, and says when |
| It waits for midnight | The [limit for a day](keys-and-money.md#the-limit-for-a-day) is reached |
| A tool server doesn't start | See [below](#a-tool-server-doesnt-start) |
| Two agents wake each other again and again | See [below](#two-agents-wake-each-other) |
| It can't reach the company | Is the internet there? In a company there may be a proxy: assemblome uses `HTTPS_PROXY`, and on Windows also the settings of the system |
| It forgets what you just said, with a model on your own computer | Its [context length](keys-and-money.md#a-model-on-your-own-computer) is too small |

`/failures` in the conversation, or `assemblome failures` in a terminal, lists what went wrong, the newest first.

## Two agents wake each other

This can happen when each of the two has a rule for waking on the other's file `logs/failures.log`, and the provider refuses the requests: each one that is refused leaves a line there. It goes on until the provider accepts requests again or one of the two rules is gone. Don't count on the [limit for a day](keys-and-money.md#the-limit-for-a-day) to end it: we haven't tried whether refused requests cost anything.

This shows all rules:

```text
/rule list
```

Take one of the two out with its name, here `mirror`:

```text
/rule remove mirror
```

## A tool server doesn't start

A tool server waits until somebody has said yes to it, when a file in the folder names it or a `.env` fills in what it starts. You are asked when you start the agent in a terminal. While it runs, also as a service, this says yes to all that wait:

```sh
assemblome mcp yes
```

If the answer says that you haven't seen something yet, read what it shows and type it once more. `assemblome mcp no` leaves them out.

## The update isn't there

When `assemblome --version` still says the number from before: the new file has to be started with the word `install` once. [Update](update-and-leave.md#update) has the lines.

## Tell us

[Open an issue](../../../issues/new/choose) and say what you did, what you saw and what you had expected. These help most:

- what `assemblome --version` says
- your system, such as Windows 11, macOS 15 or Ubuntu 24.04
- what `assemblome doctor` says

**Read it over before you send it.** Everybody can read issues. The doctor never shows a key, but it names folders, and your name may be in them. **Never paste a key,** nor the files `provider-keys` and `.env`, nor a conversation that is private.
