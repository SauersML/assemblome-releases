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
| No answer any more, and `/settings` does nothing | See [below](#no-answer-any-more) |
| A tool server doesn't start | See [below](#a-tool-server-doesnt-start) |
| It writes again and again about its own files, and nobody has asked it to | See [below](#it-wakes-itself-again-and-again) |
| It can't reach the company | Is the internet there? In a company there may be a proxy: assemblome uses `HTTPS_PROXY`, and on Windows also the settings of the system |
| It forgets what you just said, with a model on your own computer | Its [context length](keys-and-money.md#a-model-on-your-own-computer) is too small |

`/failures` in the conversation, or `assemblome failures` in a terminal, lists what went wrong, the newest first.

## No answer any more

In 0.3.6 this can happen in line mode, which writes plain lines and draws no screen (`--linear` or `ACCESSIBLE=1`). The [limit for a day](keys-and-money.md#the-limit-for-a-day) is used up, and so are the 20 messages that may still cost something after it. Then the next message gets no answer, and `/settings` waits behind it. Type these two, one after the other, with the number that you want:

```text
/stop
/settings set dollarsPerDay 50
```

Then write your message again. From 0.3.7 on, `/settings` works there at once: [update](update-and-leave.md#update).

## It wakes itself again and again

In 0.3.6 this can happen when a rule for waking watches files that assemblome itself writes in the agent's data folder: the folders `folders` and `logs`, or the file `logs/calls.log`. Each request changes them, and that wakes the agent again, about once a second, also when nobody is there. A rule on the file `logs/failures.log` does the same while the provider refuses the requests: each one that is refused leaves a line there. Each time costs money. It ends at the [limit for a day](keys-and-money.md#the-limit-for-a-day), and after midnight a new day begins.

Such a rule is only there if you or your agent has made it, or if it came with a recipe. This shows all rules:

```text
/rule list
```

Take it out with its name, here `mirror`:

```text
/rule remove mirror
```

On a Mac and on Linux, 0.3.6 refuses a rule for `folders`, unless its `path` is a link or, on a Mac, has other capitals. On Windows it never refuses it. A folder of your own beside the data folder isn't affected.

From 0.3.7 on, an agent no longer wakes itself like that: [update](update-and-leave.md#update). Two agents can still wake each other, when each has a rule on the other's `logs/failures.log` and the provider refuses the requests. Then take out one of the two rules.

## A tool server doesn't start

From 0.3.7 on, a tool server waits until somebody has said yes to it, when a file in the folder names it or a `.env` fills in what it starts. You are asked when you start the agent in a terminal. While it runs, also as a service, this says yes to all that wait:

```sh
assemblome mcp yes
```

If the answer says that you haven't seen something yet, read what it shows and type it once more. `assemblome mcp no` leaves them out.

## After an update it is still the old version

The new file has to be started with the word `install` once. [Update](update-and-leave.md#update) has the lines.

## Tell us

[Open an issue](../../../issues/new/choose) and say what you did, what you saw and what you had expected. These help most:

- what `assemblome --version` says
- your system, such as Windows 11, macOS 15 or Ubuntu 24.04
- what `assemblome doctor` says

**Read it over before you send it.** Everybody can read issues. The doctor never shows a key, but it names folders, and your name may be in them. **Never paste a key,** nor the files `provider-keys` and `.env`, nor a conversation that is private.
