# Bring somebody along

You can go on here with somebody you know from Claude Code, Codex, claude.ai or ChatGPT. What was said comes along word for word. The old place is only read, nothing in it changes, and you can go on using it.

Install assemblome first, talk to your agent once, and end it with `/quit`. On Windows, type `.\assemblome.exe` in place of `assemblome`, unless you have [changed that](windows.md#the-next-time).

`heron` stands for the name you choose. Look first: with `--dry-run` you read what would come along, and nothing happens yet.

## From Claude Code

This shows your newest conversations on a Mac or Linux:

```sh
ls -t ~/.claude/projects/*/*.jsonl | head
```

On Windows they are in `%USERPROFILE%\.claude\projects`. Put one of them in place of `FILE`:

```sh
assemblome import FILE --dry-run
assemblome import FILE --as heron
assemblome heron
```

**heron asks for a key,** although your first agent has one: each home has its own. Type this there, and paste the key when you are asked. It can be the same one:

```
/auth set anthropic
```

For another company it is `openai-responses`, `gemini` or `openrouter`, and heron has to be told to use it: see [another company](keys-and-money.md#another-company).

## From Codex

The same, with these files:

```sh
ls -t ~/.codex/sessions/*/*/*/rollout-*.jsonl | head
```

If a name ends in `.jsonl.zst`, unpack it first, for example with `unzstd`.

## From claude.ai

1. In the settings at claude.ai, ask for an export of your data. A link comes by mail.
2. Download it and unpack it. In the folder there is a file `conversations.json`.
3. This lists your conversations with numbers, and changes nothing:

   ```sh
   assemblome import FOLDER/conversations.json
   ```

4. Bring one along, the one you want to go on with, and talk there once. The key is asked for as [above](#from-claude-code):

   ```sh
   assemblome import FOLDER/conversations.json --as heron --conversation 3
   assemblome heron
   ```

5. Do you want others as well? `/quit`, and then name them, or write `all`. None comes twice:

   ```sh
   assemblome import FOLDER/conversations.json --as heron --conversation 2,5-7
   ```

   In the conversation, `/session list` shows them, and `/session switch 2` goes to the second one.

## From ChatGPT

1. In the settings at ChatGPT, ask for an export of your data. A link comes by mail.
2. Download the zip file and unpack it. Leave everything in it where it is.
3. Name the whole folder:

   ```sh
   assemblome import FOLDER
   assemblome import FOLDER --as heron --conversation 3
   assemblome heron
   ```

The first line lists your conversations, unless there is only one: that comes along at once, so add `--dry-run` if you only want to look. More of them come along as with [claude.ai](#from-claudeai). From ChatGPT, memories and custom versions of it don't come along: they aren't in these conversations.

## Good to know

- **It costs nothing to bring somebody along.** The next answer costs something, as always, and a long past makes it larger: the look says how much of it will be read. Later, old messages become short memories. That is about ten questions a day to the model, and you read before how many there will be. `/memory catch-up stop` ends that.
- **What had been said goes to the company of the model you use here,** as soon as you talk to them.
- **What was a tool there may be missing here.** What it had said stays in the conversation.
- **heron has a home of its own** when somebody else lives in your usual one: `~/.assemblome-heron`. Its limit for a day is its own, too.
- **"Another assemblome already lives in this data folder"** means that somebody is awake there. Type `/quit` there, or `assemblome service stop`, and try again.
- **On a server?** Send the file or the folder there first: `scp -r FOLDER robin@SERVER:`
