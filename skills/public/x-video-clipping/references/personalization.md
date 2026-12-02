# Personalization

A profile tells the skill which account to clip for, which videos to clip, and how captions should sound, so each run does not start from zero. A one-off video can run from the current prompt.

## First-use setup

1. Check for `.ai-skill-profiles/x-video-clipping.md` at the project or workspace root, or use a supplied profile.
2. If none exists and the person wants to clip videos regularly, offer **quick setup** or **generic mode**.
3. Ask one question at a time. Required fields are the destination account, the source videos, the caption perspective, the speaker name if the user chooses third person, and the apps to name in workflow clips. A writing skill or voice samples are optional. For a one-off batch, use details the user already provided and ask for a missing perspective or name before writing.
4. Ask whether they want drafts only or scheduled posts, and if scheduled, the posts per day, times, time zone and start day. Helpful fields include clips per video, clip length, where the clip list should go, numbers that need fresh confirmation, topics never to clip, and how they check a batch.
5. Summarize the answers and ask permission before copying `assets/user-profile-template.md` to the recommended path. Never edit the installed skill with personal values.

Use a per-batch perspective override when the user gives one. If an older profile lacks a perspective, ask only for the missing caption preference. Confirm new numbers and claims against the video itself. Never store passwords, cookies or tokens in the profile.

## What to collect from their account, if available

When the browser can open the account, check:

- which long videos are native on X (2 minutes or longer)
- which moments already have "Clip from" posts, so they are not clipped twice
- how their recent captions open, and their capitalisation, punctuation and emoji habits
