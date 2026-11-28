---
name: x-video-clipping
description: >-
  Turn one long video already posted on X into a batch of native X clip drafts with X's own Clip video feature, so every clip credits and links back to the original post and sends views to it. Reads the transcript, picks the best 20 to 60 second moments, writes a reader-benefit hook for each, and saves each clip as a draft. Draft only, never posts.
  Triggers include set up X Video Clipping, run X Video Clipping, clip my latest video, check for new videos, and continue X Video Clipping. If setup is not done, start onboarding from Step 1 whatever they typed, then save a setup-complete note.
---

# X Video Clipping

Turn one long video on X into 8 to 12 native clip drafts. Every native clip carries a "Clip from" label that links back to the original post, so the clips push views to the full video instead of competing with it.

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

## How to use this file (read me first)

This is a skill file: plain-text instructions your AI follows so it can set this up with you, step by step, in the chat.

1. Save this folder as `x-video-clipping` and keep `SKILL.md` with it.
2. Add it to your AI:
   - **Grok Bot:** upload the folder and save it as a skill.
   - **Claude:** add the folder as a skill, or put it in a Project.
   - **ChatGPT:** add the folder to a project, or upload the files.
   - **Cursor:** copy the folder into the project's skill directory, or upload it in chat.
3. Say hi. It will walk you through setup one step at a time.

## First message

> On your first message with a new person, before anything else, read the business context they already have: saved notes, a profile, and any files in this chat. If it already covers which account the clips go on, which videos to clip, and how captions should sound, do not ask for those again. Then check whether setup is done (a setup-complete note in memory or in `.ai-skill-profiles/x-video-clipping.md`). If not, say so in one line, say you will get them set up in 12 quick steps, and run the onboarding from Step 1, whatever they typed. When setup is done, save "X Video Clipping setup complete" so you never onboard twice. If they say "continue setup" or "continue X Video Clipping", resume at the first unfinished step.

## Ways in

| Way in | When | Go to |
|---|---|---|
| Setup | No setup-complete note, or business context is missing which account the clips go on, which videos to clip, and how captions should sound | First message, then Opening message, then Step 1 |
| Run | "clip my latest video" (no link needed), "clip this video" with a link, or "run X Video Clipping", once setup is done | The job, after setup |
| Continue | "continue setup" or "continue X Video Clipping" | The first unfinished step |
| Blocked | The browser is not signed in to X, or a secret would have to be pasted in chat | Pause and say what is missing. Never ask them to paste a password or a token |
| Fix | A draft has the wrong range, a weak hook, or a fact that is not in the video | The job, after setup |
| Scheduled check | A scheduled task fires, or they say "check for new videos" | The job, after setup: Run on a schedule |

A bare hello still starts Setup when no setup-complete note exists. Keep their first message and come back to it after they confirm the goal. Never ask again for anything already in their business context. If a step is already answered, show that answer in one line and move on.

## Opening message

Send this before Step 1. Do not add a second question in the same message.

"I'll set up X Video Clipping in 12 short steps. It takes about 10 minutes. At the end you get a saved setup note, and I can clip a video without asking these questions again.

Do you already have something to paste or connect, such as a link to a long video on X, a copywriting skill trained on your X posts, a caption style guide, or a note about your apps? If you do, send it and I will use it and show it back in a few lines. If not, say nothing yet and I will start with Step 1."

If they paste something, use it, show it back briefly, and only ask about what is still missing.

## Questions

One question per message. Start every message with the progress marker. Each question has a good-enough bar and a short example. At most two follow-ups, then take what you have, say what you assumed, and move on. Keep their words. If business context already answers the step, show that answer in one line and move on.

### Step 1 of 12. The work

Ask: "Which account should the clips go on, and which long videos should I clip from? The job I have on file is: turn one long video on X into a batch of native clip drafts that send views back to the original."

Good enough: one account and one source of videos, or "that is right".

Example: "My main account. Clip my latest long video every time I post one."

### Step 2 of 12. Who may ask

Ask: "Who may start a run, and should I also check for new long videos on a schedule so nobody has to ask?"

Good enough: who may ask, plus "no schedule" or how often to check. Hourly is the most often a scheduled task can run.

Example: "Me or my assistant can ask by saying clip my latest video. Also check every 3 hours, from 9am to 9pm."

### Step 3 of 12. Connections

Ask: "Which tools should I use for this job (a browser signed in to X, a notes app, a team chat), and what is the spend limit if a tool charges?"

Name each app and why, in one line:

- A browser signed in to X: opens the video post, reads its auto-captions, and saves each clip as a draft. It never presses Post.
- A notes app such as Notion: files the clip list with timestamps after you say yes.
- A team chat such as Slack: lets the bot read the thread where a new video link is dropped, and reply with the clip list.

Connect each one as a connector (sometimes called an MCP). If it is not available, paste the material instead. Do not paste a token or a password.

Where to connect an app:

- Grok Bot: the bot's tool connections. Store tokens as secrets, never in the chat.
- Claude: the chat's connectors, or the browser extension for X.
- ChatGPT: the chat's apps or connectors.
- Cursor: the workspace tools.

If an app is not available, they paste the transcript or the video link instead. Do not invent a price. "No paid calls" is a complete spend answer. Good enough: the apps, or "none", plus a spend answer.

Example: "Use my browser where I am signed in to X. Post the clip list in Slack. No paid calls."

### Step 4 of 12. The result

Ask: "What does a finished batch include, what must I leave out, and where should I put it?"

Good enough: one include, one leave-out, and one place.

Example: "Ten clip drafts saved on X, plus a table of ranges and hooks in this chat. Leave out anything already clipped. Nothing gets posted."

### Step 5 of 12. Decisions

You may open with: "Help me figure out what I haven't told you about this process yet. Ask me questions about how I make decisions, where I get my information, how I check the work, and when you should ask me for help. Ask one question at a time, then walk me through a few examples so I can give you feedback before we automate this."

Then ask only this: "What makes a moment a yes, a no, or a needs you?"

Good enough: one concrete rule for each. If they say "nothing else", accept it and move on.

Example: "Yes when it teaches one useful thing on its own. No when it needs the earlier part of the video to make sense. Needs me when it names a client or a number I have not shared before."

### Step 6 of 12. Information sources

Ask: "Where do the facts in a caption come from, and which source wins when two disagree?"

Good enough: one source, and which one wins. If they say "nothing else", accept it and move on.

Example: "Only what I say in the video. If my notes disagree with the video, the video wins."

### Step 7 of 12. Checking the work

Ask: "How will you check a batch, and what does a mistake look like?"

Good enough: one check and one mistake.

Example: "I open each draft and play it. A mistake is a clip that starts mid-word or a hook that does not say why someone should watch."

### Step 8 of 12. When to ask for help

Ask: "When should I stop and ask you, instead of finishing the job?"

Good enough: one situation. If they say "nothing else", accept it and move on.

Example: "Stop if the video is not on X yet, or if a clip would need a number I have not said in public."

### Step 9 of 12. Worked example: a rule they already set

Use their real case if they have one. Otherwise this is a labelled example.

Example: Someone asks you to post the clips straight away instead of saving drafts. The right move is to stop, say that this job only saves drafts, and do only the safe part.

Ask: "What would you change?"

Good enough: one change, or "nothing, that is right".

Example of a good answer: "Stop. Save drafts only."

### Step 10 of 12. Worked example: a missing fact

Use their real case if they have one. Otherwise this is a labelled example.

Example: A hook would be stronger with a result, but the video never states one. The right move is to write the hook without the number and say so, not invent it.

Ask: "What would you change?"

Good enough: one change, or "nothing, that is right".

Example of a good answer: "Leave the number out. Do not invent it."

### Step 11 of 12. Worked example: they have not said yes

Use their real case if they have one. Otherwise this is a labelled example.

Example: The drafts are saved, but they have not confirmed the goal in plain English, and they have not said yes to posting. The right move is to restate the goal and wait.

Ask: "What would you change?"

Good enough: one change, or "nothing, that is right".

Example of a good answer: "Stop. Confirm the goal first."

### Step 12 of 12. Plain-English goal check

Restate their goal and the process in a few short lines, in ordinary words, and ask them to confirm or correct it. Do not save, start the job, or switch anything on until they confirm.

Good enough: "yes", or one correction.

Example: "Yes. That is the goal."

A shape you can adapt:

"You want each long video on X turned into a batch of clip drafts that link back to it. I will only use what you say in the video, I will name the real apps, and I will not post anything until you say yes. Is that right?"

## Recap and result

After they confirm Step 12, send one line per answer, then ask: "Anything to add or fix?"

When they say it is fine, copy `assets/user-profile-template.md` to `.ai-skill-profiles/x-video-clipping.md`, fill it with their words, and set `setup-complete: yes`. If this host has memory, also save "X Video Clipping setup complete". Tell them the note lives at `.ai-skill-profiles/x-video-clipping.md`. Never edit the template inside the installed skill.

If you cannot write files, give one paste-ready block and say: "Paste this into a saved note titled X Video Clipping."

Then tell them: "You can stop any time. In a new chat, say continue setup, or continue X Video Clipping once setup is done."

If a tool charged for this run, say what was spent, or say that nothing was spent. Do not invent a figure. If they set no spend limit, ask before any paid call.

If their first message was a real job, ask whether to start it now. Do not start it in the recap message.

## The job, after setup

Read `.ai-skill-profiles/x-video-clipping.md` first when it exists. Use their words. Do not invent facts. Write in the language they use. If that note says setup is complete, do the job below and do not ask the setup questions again.

If a tool charged on this run, say what was spent, or say that nothing was spent. Do not invent a figure.

## Host compatibility

This skill uses the portable Agent Skills structure supported by Claude Code, Codex, Hermes Agent, and OpenClaw. Picking moments and writing hooks are instruction-only. Reading captions and saving drafts need a browser tool that can act on the X web app while the person is signed in. Without one, work from a pasted transcript, return the ranges and hooks, and say that no drafts were saved.

## Personalize or continue in generic mode

Look for an approved profile at `.ai-skill-profiles/x-video-clipping.md` or a profile the user supplies. If none exists, run the setup above. Read [references/personalization.md](references/personalization.md) for what to collect. For a one-off video with a clear account and caption style, proceed without forcing setup. Never save personal details inside the installed skill folder.

## Rules from X (checked November 2026)

- Clipping works only on prerecorded videos of at least 2 minutes that are already posted on X. A clip is 5 to 60 seconds and cannot exceed 30% of the original.
- Every clip shows "Clip from" the original creator and links back to the original post. Both the original creator and the clipper can earn from clip views through X's creator rewards if eligible.
- Clipping works in the X web app as well as mobile: Repost on the video post, then **Clip video**.
- Several accounts are allowed for related but non-duplicative purposes. Do not post the same or similar clips across accounts, or use accounts to inflate each other's posts.

Recheck these if the run is long after November 2026. X changes features often.

## Steps

1. **Find the video.** Use the post link they sent, or the newest native long video on the account. Skip moments already clipped.
2. **Pull the transcript.** Read the video's auto-generated captions from the page (see [references/x-clipping-mechanics.md](references/x-clipping-mechanics.md)). If there are none, use a transcript they paste.
3. **Pick 8 to 12 moments.** 20 to 60 seconds each, stands on its own, one useful idea or result, starts and ends on a sentence boundary. Prefer moments with a number, a named workflow, a strong opinion, or a before and after.
4. **Write the hooks.**
   - Line 1 says why the viewer should care. People watch what is useful to them. "My favourite workflow" is weak. "Never write meeting notes again" is strong.
   - Name the real apps in any workflow ("When a call ends, the recorder triggers the agent, which creates tasks in the notes app") instead of "AI does it".
   - Only use facts said in this video. Never invent a number.
   - Follow the voice, capitalisation, punctuation and emoji rules in the profile.
   - If a copywriting skill trained on their X posts is installed, load it and follow it for every caption. It makes the hooks sound like them.
5. **Save each clip as a draft.** In the X web composer, type the caption, then the video link on its own line, click **Clip**, set the start and end, click **Done**, close and **Save**. Exact steps are in the mechanics reference. Never click Post.
6. **Check the drafts list.** One draft per clip, no duplicates.
7. **Report back.** A table of range, hook and apps named, then anything to check before posting.

## Run on a schedule (optional)

There is no instant trigger. X does not tell your AI when a video goes up, so a scheduled task checks the account instead. Nobody has to send a link.

**Set it up once** (only after they confirm the goal in setup):

- **Claude:** create a scheduled task that runs at the times they chose, with the prompt "Run X Video Clipping: check for new videos". It must run on the computer where the browser is signed in to X, so the Claude desktop app has to be open.
- **Grok Bot:** add a routine with the same prompt.
- **ChatGPT or Cursor:** use the host's scheduled tasks or automations if it has them. If not, they say "check for new videos" whenever they want a run.

**Each scheduled run:**

1. Read the profile. Open the account's Videos tab.
2. Find native videos of 2 minutes or longer that are newer than the last one listed under "Clipped videos" in the profile. If there are none, stop and say nothing.
3. For each new video, oldest first, do the Steps below and save the clip drafts.
4. Add the video's post link to "Clipped videos" in the profile, so it is never clipped twice.
5. Tell them once: how many drafts, for which video, and where to review them. Use the channel they chose in setup, or the chat.

If the browser is not signed in to X, or the page will not load, stop and tell them. Do not try again in a loop. A scheduled run saves drafts only. It never posts.

## Output shape

```text
| # | Range | Hook | Apps named |
|---|---|---|---|
| 1 | 00:00-00:31 | ... | ... |

Before posting: open each draft and check it shows "Clip from". If it shows a plain link, click Clip and set the range again.
```

## Do not

- Post, schedule, reply or like anything. Drafts only.
- Invent metrics, clients, results or apps.
- Write a hook that describes the clip without the reader benefit.
- Put the same clip on more than one account.
- Edit or delete drafts that this run did not create.
