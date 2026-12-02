# X Video Clipping

Turn one long video on X into a batch of native clip drafts. Every clip credits the original post and links back to it, so the clips send views to the full video.

When you import it, it walks you through setup step by step in the chat, one question at a time.

> **You need a browser your AI can control, signed in to X.** The AI clips and saves drafts by working in your own browser, on your logged-in X account. On Claude, install the [Claude in Chrome](https://claude.com/chrome) extension (paid Claude plans, desktop Google Chrome only), sign in to it with your Claude account, and sign in to X in that same Chrome. If Claude defaults to its own built-in browser, switch it to Chrome in Settings → Capabilities → Preferred browser, because the built-in browser is not signed in to your X account. On Grok Bot, ChatGPT or Cursor, connect their browser tool instead. Without a browser it can still pick moments and write hooks from a transcript you paste, but it cannot save drafts on X.

![X Video Clipping workflow](assets/x-clipping-workflow.png)

<details>
<summary>Diagram source (Mermaid)</summary>

```mermaid
flowchart LR
  Post["post a long<br>video on x"] --> Tx["ai pulls the<br>transcript"]
  Tx --> Pick["ai picks 20–60s<br>moments + hooks"]
  Pick --> Clip["ai clips +<br>saves drafts"]
  Clip --> Ok["◆ you review<br>+ post"]
  Ok --> Back["clip links back<br>to the original"]
```

</details>

## What it does and what it doesn't do

It does:

- Walks you through setup step by step on a new chat, then does the X Video Clipping job.
- Reads business context you already saved so you are not asked twice.
- Reads the video's auto-captions on X, picks 8 to 12 moments of 20 to 60 seconds, and writes a reader-benefit hook for each that names the real apps.
- Saves each clip as a draft on X with X's own Clip video feature, or schedules them on X if you choose a posting schedule during setup (how many a day, what times, from when).
- Can check your account on a schedule and clip each new long video on its own, so you never have to send a link.
- Saves a setup note, or gives you one block to paste, and tells you where it lives.

It does not:

- Post anything straight away, reply or like. It only schedules if you asked for a schedule.
- Invent numbers, results or apps that are not in the video.
- Put the same clip on more than one account.

## Caption voice

For best results, import an X copywriting skill trained on your own posts. Use your full post history if you have it, or share a style guide or a few posts that sound like you. The [built-in caption guide](references/caption-writing.md) also works on its own.

During setup, choose first person (“I”) or third person (the speaker’s name). You can change that choice for any batch. If you choose third person, give the name you want in the captions.

## What's in the folder

```text
x-video-clipping/
├── agents/
│   └── openai.yaml
├── assets/
│   ├── user-profile-template.md
│   └── x-clipping-workflow.png
├── references/
│   ├── personalization.md
│   ├── caption-writing.md
│   └── x-clipping-mechanics.md
├── README.md
└── SKILL.md
```

Keep the folder name exactly `x-video-clipping`.

## How to install it

Keep these files together. Do not rename the folder.

### Grok Bot

1. Open the agent you want to teach.
2. Add a skill and upload this whole folder.

### Claude

1. Install the [Claude in Chrome](https://claude.com/chrome) extension, sign in to it with your Claude account, and make sure you are signed in to X in that Chrome.
2. Copy this folder to `~/.claude/skills/x-video-clipping/` for yourself, or to the project's `.claude/skills/x-video-clipping/`.
3. Start a new chat so the skill is picked up.

### ChatGPT

1. In a project that accepts skills, add this folder. If the project only accepts files, add `SKILL.md` and `README.md` together and keep the `assets` and `references` folders with them.
2. Start a new chat.

### Cursor

1. Copy this folder to the project's `.cursor/skills/x-video-clipping/`, or to `~/.cursor/skills/x-video-clipping/` if you want it in every project.
2. Start a new chat.

Then just say hi. It will walk you through setup.

## What it needs from you

- a long video (2 minutes or more) already posted natively on X
- the Claude in Chrome extension (on Claude) or another browser tool your AI can control, signed in to X. Without it you get ranges and hooks but no saved drafts
- first-person or third-person captions, with the speaker’s name for third person
- any preferences for tone and which app names to include

## Licence

© 2026 ELISA COLLETE MARKETING MANAGEMENT SOC LLC
