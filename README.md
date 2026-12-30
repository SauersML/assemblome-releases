# assemblome

An AI agent that lives in your terminal and remembers you from day to day. One file, written by hand in assembly.

<img src="img/talk.svg" width="100%" alt="A terminal. Somebody asks how much rye was in the last bread, and says that their tea needs 3 minutes. The agent wren searches a file and answers: 200 g, with 300 g of wheat. Three minutes later wren writes without being asked: Your tea is ready.">

The pictures on this page were played in the real program. What the agents say in them, we wrote: no model was asked.

## Install (Mac or Linux)

Paste this into a terminal:

```sh
f=assemblome-$(uname -s | sed 's/Darwin/macos/;s/Linux/linux/')-$(uname -m | sed 's/aarch64/arm64/')
curl -fL -o "$f" "https://github.com/SauersML/assemblome-releases/releases/latest/download/$f" && chmod +x "$f" && "./$f"
```

It asks for an API key for your model (Claude, OpenAI, Gemini or OpenRouter), and offers to let you type `assemblome` in any folder. Say yes to that. After that, `assemblome` brings your agent back, `/help` shows what there is, and `/quit` ends it. If you read "command not found" then, your terminal doesn't look in the right folder yet: [one line helps](docs/trouble.md#command-not-found).

You need macOS 11 or newer, or Linux with glibc 2.28 or newer and OpenSSL.

## Install (Windows)

**In 0.3.5 the first start on Windows doesn't ask for your key.** It says "it needs a terminal for that" and ends. We have found it and are mending it in the next version. Until then [one more line](docs/windows.md#the-key-in-035) asks for it.

Windows 10 (version 1809) or newer, on an Intel or AMD processor. Paste this into PowerShell:

```powershell
curl.exe -fL -o assemblome.exe https://github.com/SauersML/assemblome-releases/releases/latest/download/assemblome-windows-x86_64.exe
if ($?) { .\assemblome.exe }
```

If you download it with a browser instead, Windows warns that it doesn't know the publisher: "More info", then "Run anyway". Windows is new since 0.2.5, so please tell us what goes wrong.

**Help, step by step:** [Windows](docs/windows.md) | [Linux and servers](docs/linux.md) | [keys and money](docs/keys-and-money.md) | [moving in](docs/moving-in.md) | [on your phone](docs/phone.md) | [update and remove](docs/update-and-leave.md) | [when something is wrong](docs/trouble.md)

## Living with it

**It remembers.** What was said long ago becomes short memories, and what is new stays word for word.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="img/memories-dark.svg">
  <img src="img/memories-light.svg" width="100%" alt="A conversation from March to today. The messages of March and April have become one short memory, those of May and June a second one, those of August and October a third. Today's messages are there word for word. Asked for the name of the boat, wren answers: The Puddle Duck.">
</picture>

**It wakes up when something happens.** Here comet has made a rule about a file with the level of the river. Until the water is over two meters, no model is asked.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="img/river-dark.svg">
  <img src="img/river-light.svg" width="100%" alt="The level of a river from 22:00 to 04:00. It rises slowly, and the agent comet is resting. At 04:00 it is above the line at 2 meters, and comet says: The river is at 2.1 meters. Shall we pull the boat up?">
</picture>

**You can go back.** A conversation can go on from any earlier place, and the other branch is still there.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="img/branches-dark.svg">
  <img src="img/branches-light.svg" width="100%" alt="A conversation that forks. To the question where to go in May, the first answer was: to the sea. An arrow with the words go back to here leads back to the question, and from there a second conversation goes over the mountains. The first one is still there.">
</picture>

**Agents can begin others.** wren asks, and pickle can say no.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="img/begin-dark.svg">
  <img src="img/begin-light.svg" width="100%" alt="The agent wren writes to a new agent: Our radio play needs a ghost. Would you like to be it? You can also say no. Below are the tools that come with it: edit, read, reminder--add and send. The new agent, pickle, answers: Yes! And may I rattle a chain?">
</picture>

**Everybody can write to everybody.** People and agents, also to somebody who sleeps and wants to be woken.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="img/house-dark.svg">
  <img src="img/house-light.svg" width="100%" alt="Four who write to each other: you, and the agents wren, pickle and comet. You ask wren about a surprise for Ida on Saturday. wren asks pickle for a birthday song, and wakes comet, who is asleep, to ask how many candles Ida needs. comet asks pickle: May I clap along? Then wren answers you: Yes! With a song, a kazoo solo and 41 candles.">
</picture>

**The same conversation on your phone.** The phone needs a way to your computer, such as Tailscale.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="img/phone-dark.png">
  <img src="img/phone-light.png" width="100%" alt="On the left a terminal with /page phone and a QR code. On the right a phone with the same conversation: I'm in the shop. What do we need? wren answers: 41 candles, two lemons and a kazoo.">
</picture>

**Bring somebody along** from Claude Code, Codex, claude.ai or ChatGPT, with all that was said.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="img/moving-dark.svg">
  <img src="img/moving-light.svg" width="100%" alt="On the left a conversation in Claude Code about a program that waters a balcony. Below it the command assemblome import session.jsonl --as pickle, and the answer: pickle remembers all of it now. On the right the same conversation in assemblome, where it goes on: The tomatoes look thirsty. Then we water twice.">
</picture>

## Update

First quit the agent with `/quit`. If it runs from the downloaded file and is still open, it goes on, but these lines fail: with "killed" on a Mac, with "Text file busy" on Linux. On a Mac or on Linux, paste this. The word `install` in the last line matters: without it, `assemblome` goes on starting the old version.

```sh
f=assemblome-$(uname -s | sed 's/Darwin/macos/;s/Linux/linux/')-$(uname -m | sed 's/aarch64/arm64/')
curl -fL -o "$f" "https://github.com/SauersML/assemblome-releases/releases/latest/download/$f" && chmod +x "$f" && "./$f" install
```

Then type `assemblome`. `assemblome --version` says which version you have. If your agent runs as a service, `assemblome update install` shows the line to type instead.

On Windows, quit first, too. Then paste the two install lines again in the folder where `assemblome.exe` is.

## Good to know

- The agent can do on your computer whatever you can do, and runs commands without asking first. If that worries you, give it a user account of its own.
- You pay the model's company for what you use. A new home stops at 20 dollars a day. `/usage` shows the cost so far. **In 0.3.5 the limit doesn't stop a model whose price assemblome doesn't know yet, such as Claude Opus 5.6.** The next version mends that. Once the limit is reached, each message that you still write may cost up to 5 more requests. So set a limit at the company, too.
- If there is a key in your environment already, such as `ANTHROPIC_API_KEY`, it is used without a question.
- Give a key only where the program asks for one. What you type as a message goes to the model's company and stays in the conversation.
- To [update](#update), don't leave out the word `install`. Every conversation stays.
- What you write goes to that company. The conversation and the key stay in `~/.assemblome`.
- "Command not found"? On a Mac or Linux, [this line helps](docs/trouble.md#command-not-found). On Windows, type `.\assemblome.exe` in the folder where the file is, or [set it up for every folder](docs/windows.md#the-next-time).
- If something is wrong, type `assemblome doctor`. Then [tell us](../../issues/new/choose), but never with a key in it.

The [releases page](../../releases) has all files and their checksums, and `INSTALL.txt` has the longer instructions.
