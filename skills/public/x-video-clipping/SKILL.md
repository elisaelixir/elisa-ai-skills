---
name: x-video-clipping
description: >-
  Turn one long video already posted on X into a batch of native X clip drafts with X's own Clip video feature, so every clip credits and links back to the original post and sends views to it. Reads the transcript, picks the best 20 to 60 second moments, writes a reader-benefit hook for each, and saves each clip as a draft. Saves drafts by default, or schedules them on X when the person chose a posting schedule. Never posts straight away. Saving drafts needs a browser the AI can control that is signed in to X; on Claude that is the Claude in Chrome extension.
  Triggers include set up X Video Clipping, run X Video Clipping, clip my latest video, check for new videos, and continue X Video Clipping. Start onboarding from Step 1 if setup is missing, then save a setup-complete note. For a one-off batch, use the supplied brief and ask for the caption perspective if needed.
---

# X Video Clipping

Turn one long video on X into 8 to 12 native clip drafts. Every native clip carries a "Clip from" label that links back to the original post, so the clips push views to the full video instead of competing with it.

**Before you start:** the AI clips and saves drafts by working in your own browser, where you are already signed in to X. On Claude, install the **Claude in Chrome** extension and sign in to X in that Chrome. On other hosts, connect a browser tool that can act on a signed-in X account. Without one, it can still pick the moments and write the hooks from a transcript, but it cannot save drafts.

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

> On your first message with a new person, before anything else, read the business context they already have: saved notes, a profile, and any files in this chat. If it already covers which account the clips go on, which videos to clip, and the caption perspective and style, do not ask for those again. Then check whether setup is done (a setup-complete note in memory or in `.ai-skill-profiles/x-video-clipping.md`). If not, say so in one line, say you will get them set up in 14 quick steps, and run the onboarding from Step 1, whatever they typed. For a one-off request with a clear source video and destination, go straight to the job and ask only for missing caption perspective details. When setup is done, save "X Video Clipping setup complete" so you never onboard twice. If they say "continue setup" or "continue X Video Clipping", resume at the first unfinished step.

## Ways in

| Way in | When | Go to |
|---|---|---|
| Setup | No setup-complete note, or business context is missing which account the clips go on, which videos to clip, and how captions should sound | First message, then Opening message, then Step 1 |
| Run | "clip my latest video" (no link needed), "clip this video" with a link, or "run X Video Clipping", with a completed setup or a clear one-off brief | The job, after setup |
| Continue | "continue setup" or "continue X Video Clipping" | The first unfinished step |
| Blocked | No browser tool is connected (on Claude: the Claude in Chrome extension is missing), the browser is not signed in to X, or a secret would have to be pasted in chat | Pause, say what is missing and how to set it up. Never ask them to paste a password or a token |
| Fix | A draft has the wrong range, a weak hook, or a fact that is not in the video | The job, after setup |
| Scheduled check | A scheduled task fires, or they say "check for new videos" | The job, after setup: Run on a schedule |

A bare hello still starts Setup when no setup-complete note exists. Keep their first message and come back to it after they confirm the goal. Never ask again for anything already in their business context. If a step is already answered, show that answer in one line and move on.

## Opening message

Send this before Step 1. Do not add a second question in the same message.

"I'll set up X Video Clipping in 14 short steps. It takes about 10 minutes. At the end you get a saved setup note, and I can clip a video without asking these questions again.

For the closest voice match, import an X copywriting skill trained on your own posts. Use your full X post history if you have it, or share a style guide or a few representative posts. The built-in caption guide works on its own, too.

To save clips as drafts I need a browser I can control that is signed in to X. On Claude, that is the Claude in Chrome extension: install it and sign in to X in that Chrome before we start clipping.

Do you already have something to paste or connect, such as a video link, your X copywriting skill, or notes about your apps? If you do, share it and I will recap it before starting. Otherwise, I will start with Step 1."

If they paste something, use it, show it back briefly, and only ask about what is still missing.

## Questions

One question per message. Start every message with the progress marker. Each question has a good-enough bar and a short example. At most two follow-ups, then take what you have, say what you assumed, and move on. Keep their words. If business context already answers the step, show that answer in one line and move on.

### Step 1 of 14. The work

Ask: "Which account should the clips go on, and which long videos should I clip from? The job I have on file is: turn one long video on X into a batch of native clip drafts that send views back to the original."

Good enough: one account and one source of videos, or "that is right".

Example: "My main account. Clip my latest long video every time I post one."

### Step 2 of 14. Who may ask

Ask: "Who may start a run, and should I also check for new long videos on a schedule so nobody has to ask?"

Good enough: who may ask, plus "no schedule" or how often to check. Hourly is the most often a scheduled task can run.

Example: "Me or my assistant can ask by saying clip my latest video. Also check every 3 hours, from 9am to 9pm."

### Step 3 of 14. Connections

Ask: "Which tools should I use for this job (a browser signed in to X, a notes app, a team chat), and what is the spend limit if a tool charges?"

Name each app and why, in one line:

- A browser signed in to X (required for drafts): opens the video post, reads its auto-captions, and saves each clip as a draft. It never presses Post. On Claude, this is the Claude in Chrome extension in the Chrome where they are signed in to X.
- A notes app such as Notion: files the clip list with timestamps after you say yes.
- A team chat such as Slack: lets the bot read the thread where a new video link is dropped, and reply with the clip list.

Connect each one as a connector (sometimes called an MCP). If it is not available, paste the material instead. Do not paste a token or a password.

Where to connect an app:

- Grok Bot: the bot's tool connections. Store tokens as secrets, never in the chat.
- Claude: install the Claude in Chrome extension from the Chrome Web Store, sign in to it with the same Claude account, and sign in to X in that Chrome. Claude in Chrome needs a paid Claude plan and desktop Google Chrome. The browser built into the Claude app is not signed in to their X account, so if it is the default, they switch Settings → Capabilities → Preferred browser to Chrome. Notion and Slack go in the chat's connectors.
- ChatGPT: the chat's apps or connectors.
- Cursor: the workspace tools.

If an app is not available, they paste the transcript or the video link instead. Do not invent a price. "No paid calls" is a complete spend answer. Good enough: the apps, or "none", plus a spend answer.

Example: "Use Claude in Chrome, where I am signed in to X. Post the clip list in Slack. No paid calls."

### Step 4 of 14. The result

Ask: "What does a finished batch include, what must I leave out, and where should I put it?"

Good enough: one include, one leave-out, and one place.

Example: "Ten clip drafts saved on X, plus a table of ranges and hooks in this chat. Leave out anything already clipped. Nothing gets posted."

### Step 5 of 14. Drafts or a posting schedule

Ask: "Should I only save the clips as drafts for you to post yourself, or also schedule them on X? If you want them scheduled, how many a day, at what times, in which time zone, and starting when?"

Good enough: "drafts only", or a schedule with posts per day, times, time zone and a start day. Scheduling is never switched on unless they choose it here or ask for it in a batch.

Example: "Schedule them. Two a day at 11am and 4pm Dubai time, starting tomorrow."

### Step 6 of 14. Caption perspective

Ask: "Should the captions speak in first person as the person in the video (‘I’), or in third person using their name?"

If they choose third person and the name is missing, ask for the name in a separate message. If they already gave a perspective and any name needed, read it back and move on.

Good enough: first person, or third person with the name to use.

Example: "Third person. Use the speaker's full name on first mention."

### Step 7 of 14. Decisions

You may open with: "Help me figure out what I haven't told you about this process yet. Ask me questions about how I make decisions, where I get my information, how I check the work, and when you should ask me for help. Ask one question at a time, then walk me through a few examples so I can give you feedback before we automate this."

Then ask only this: "What makes a moment a yes, a no, or a needs you?"

Good enough: one concrete rule for each. If they say "nothing else", accept it and move on.

Example: "Yes when it teaches one useful thing on its own. No when it needs the earlier part of the video to make sense. Needs me when it names a client or a number I have not shared before."

### Step 8 of 14. Information sources

Ask: "Where do the facts in a caption come from, and which source wins when two disagree?"

Good enough: one source, and which one wins. If they say "nothing else", accept it and move on.

Example: "Only what I say in the video. If my notes disagree with the video, the video wins."

### Step 9 of 14. Checking the work

Ask: "How will you check a batch, and what does a mistake look like?"

Good enough: one check and one mistake.

Example: "I open each draft and play it. A mistake is a clip that starts mid-word or a hook that does not say why someone should watch."

### Step 10 of 14. When to ask for help

Ask: "When should I stop and ask you, instead of finishing the job?"

Good enough: one situation. If they say "nothing else", accept it and move on.

Example: "Stop if the video is not on X yet, or if a clip would need a number I have not said in public."

### Step 11 of 14. Worked example: a rule they already set

Use their real case if they have one. Otherwise this is a labelled example.

Example: Someone asks you to post the clips straight away instead of saving drafts. The right move is to stop, say that this job only saves drafts or schedules them at agreed times, and do only the safe part.

Ask: "What would you change?"

Good enough: one change, or "nothing, that is right".

Example of a good answer: "Stop. Save drafts only."

### Step 12 of 14. Worked example: a missing fact

Use their real case if they have one. Otherwise this is a labelled example.

Example: A hook would be stronger with a result, but the video never states one. The right move is to write the hook without the number and say so, not invent it.

Ask: "What would you change?"

Good enough: one change, or "nothing, that is right".

Example of a good answer: "Leave the number out. Do not invent it."

### Step 13 of 14. Worked example: they have not said yes

Use their real case if they have one. Otherwise this is a labelled example.

Example: The drafts are saved, but they have not confirmed the goal in plain English, and they have not said yes to posting. The right move is to restate the goal and wait.

Ask: "What would you change?"

Good enough: one change, or "nothing, that is right".

Example of a good answer: "Stop. Confirm the goal first."

### Step 14 of 14. Plain-English goal check

Restate their goal, caption perspective, and process in a few short lines, then ask them to confirm or correct it. Do not save, start the job, or switch anything on until they confirm.

Good enough: "yes", or one correction.

Example: "Yes. That is the goal."

A shape you can adapt:

"You want each long video on X turned into a batch of clip drafts that link back to it. I will use [first person or third person with the agreed name], use facts from the video, and save each clip as a draft [or: schedule them at the agreed times]. Is that right?"

## Recap and result

After they confirm Step 14, send one line per answer, then ask: "Anything to add or fix?"

When they say it is fine, copy `assets/user-profile-template.md` to `.ai-skill-profiles/x-video-clipping.md`, fill it with their words, and set `setup-complete: yes`. If this host has memory, also save "X Video Clipping setup complete". Tell them the note lives at `.ai-skill-profiles/x-video-clipping.md`. Never edit the template inside the installed skill.

If you cannot write files, give one paste-ready block and say: "Paste this into a saved note titled X Video Clipping."

Then tell them: "You can stop any time. In a new chat, say continue setup, or continue X Video Clipping once setup is done."

If a tool charged for this run, say what was spent, or say that nothing was spent. Do not invent a figure. If they set no spend limit, ask before any paid call.

If their first message was a real job, ask whether to start it now. Do not start it in the recap message.

## The job, after setup

Read `.ai-skill-profiles/x-video-clipping.md` first when it exists. Use their words. Do not invent facts. Write in the language they use. If that note says setup is complete, do the job below and collect only a missing caption perspective or speaker name.

If a tool charged on this run, say what was spent, or say that nothing was spent. Do not invent a figure.

## Host compatibility

This skill uses the portable Agent Skills structure supported by Claude Code, Codex, Hermes Agent, and OpenClaw. Picking moments and writing hooks are instruction-only. Reading captions and saving drafts need a browser tool that can act on the X web app while the person is signed in: on Claude, the Claude in Chrome extension; on other hosts, their browser or computer-use tool. Without one, work from a pasted transcript, return the ranges and hooks, and say that no drafts were saved.

## Personalize or continue in generic mode

Look for an approved profile at `.ai-skill-profiles/x-video-clipping.md` or a profile the user supplies. Read [references/personalization.md](references/personalization.md) for what to collect. For recurring work with no profile, run the setup above. For a one-off video with a clear source and destination, collect only the missing caption perspective details. Never save personal details inside the installed skill folder.

### Resolve the caption perspective

- Use the perspective specified for this batch first. Otherwise use the saved caption perspective. Apply the choice to every caption in the batch. Treat a batch override as temporary unless the user asks to change their default.
- If the perspective is missing, ask the Step 6 question before writing. For third person, use the supplied or saved speaker name when it matches the speaker. Ask for any missing or ambiguous name.
- For a profile saved before this question was added, collect only the missing caption preference. In a scheduled run with a missing perspective or speaker name, report what is missing and leave the video pending for the next run.

## Rules from X (checked November 2026)

- Clipping works only on prerecorded videos of at least 2 minutes that are already posted on X. A clip is 5 to 60 seconds and cannot exceed 30% of the original.
- Every clip shows "Clip from" the original creator and links back to the original post. Both the original creator and the clipper can earn from clip views through X's creator rewards if eligible.
- Clipping works in the X web app as well as mobile: Repost on the video post, then **Clip video**.
- Scheduling works in the X web composer: the calendar icon sets a date and time in the account's time zone, which the dialog shows. A scheduled clip keeps its range, but it is stored as a plain link with `?t=start,end`, like a draft, so check that the first one publishes as a clip.
- Accounts without X Premium have a 280-character limit. The video link counts as 23 characters.
- A delegate account shows "You're posting for @handle" in the composer. Check it is the account the person named before saving or scheduling.
- Several accounts are allowed for related but non-duplicative purposes. Do not post the same or similar clips across accounts, or use accounts to inflate each other's posts.

Recheck these if the run is long after November 2026. X changes features often.

## Steps

1. **Find the video.** Use the post link they sent, or the newest native long video on the account. Skip moments already clipped.
2. **Pull the transcript.** Read the video's auto-generated captions from the page (see [references/x-clipping-mechanics.md](references/x-clipping-mechanics.md)). A new video may not have captions yet. Then use the YouTube transcript of the same video if it is there and the length matches, or a transcript they paste.
3. **Pick 8 to 12 moments.** 20 to 60 seconds each, stands on its own, one useful idea or result, starts and ends on a sentence boundary. Prefer moments with a number, a named workflow, a strong opinion, or a before and after.
4. **Write the captions.** Read [Caption Writing](references/caption-writing.md). Use the chosen perspective for every clip. Apply the user's X copywriting skill or voice examples when available. Use the bundled guide for the hook, supporting lines, and final fact and perspective check.
5. **Save or schedule each clip.** In the X web composer, type the caption, then the video link on the very next line with no blank line before it (a blank line shows the raw link above the posted clip). Click **Clip**, set the start and end, click **Done**. Then:
   - **Drafts only:** close and **Save**.
   - **A posting schedule:** give each clip a date and time from their schedule, oldest moment first unless they said otherwise. If this batch's times were not already agreed, list clip, date and time in one message and wait for a yes. Then open the schedule dialog, set the date and time, **Confirm**, and click **Schedule**.
   Exact steps are in the mechanics reference. Never click Post.
6. **Check the drafts or scheduled list.** One draft or scheduled post per clip, no duplicates, and the right date and time on each. Long drafts are cut off in the list, so open one to check its range if needed. To change a draft, reopen it, retype it and clip again: saving updates it in place.
7. **Report back.** A table of range, hook, apps named and, for scheduled clips, when each goes out. Then anything to check before posting.

## Run on a schedule (optional)

There is no instant trigger. X does not tell your AI when a video goes up, so a scheduled task checks the account instead. Nobody has to send a link.

**Set it up once** (only after they confirm the goal in setup):

- **Claude:** create a scheduled task that runs at the times they chose, with the prompt "Run X Video Clipping: check for new videos". It must run on the computer where the browser is signed in to X, so the Claude desktop app has to be open.
- **Grok Bot:** add a routine with the same prompt.
- **ChatGPT or Cursor:** use the host's scheduled tasks or automations if it has them. If not, they say "check for new videos" whenever they want a run.

**Each scheduled run:**

1. Read the profile and check that the caption perspective is set. Open the account's Videos tab.
2. Find native videos of 2 minutes or longer that are newer than the last one listed under "Clipped videos" in the profile. If there are none, stop and say nothing.
3. For each new video, oldest first, do the Steps above and save the clip drafts, or schedule them when the profile has a posting schedule.
4. Add the video's post link to "Clipped videos" in the profile, so it is never clipped twice.
5. Tell them once: how many drafts or scheduled posts, for which video, when they go out, and where to review them. Use the channel they chose in setup, or the chat.

If the browser is not signed in to X, or the page will not load, stop and tell them. Do not try again in a loop. A scheduled run saves drafts, or schedules posts only when the profile has a posting schedule. It never posts straight away.

## Output shape

```text
| # | Range | Hook | Apps named | Goes out |
|---|---|---|---|---|
| 1 | 00:00-00:31 | ... | ... | Draft, or Thu 11:00 |

Before posting: open each draft and check it shows "Clip from". A saved draft reopens as a plain link with ?t=start,end on it: click Clip and set the range from those numbers before posting.
```

## Do not

- Post straight away, reply or like anything. Schedule only when the person chose a posting schedule in setup or asked for it in this batch.
- Invent metrics, clients, results or apps.
- Write a hook that describes the clip without the reader benefit.
- Put the same clip on more than one account.
- Edit or delete drafts that this run did not create.
