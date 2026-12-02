# X clipping mechanics

Working notes for the browser steps. Tested on the X web app on 27 November and 2 December 2026. X changes its markup often, so if a selector stops matching, look for the same `aria-label` or visible text before guessing.

## 1. Read the auto-caption transcript

Open the video post in a tab, turn on network tracking, then reload so the video requests are captured. Look for the master playlist on `video.twimg.com/amplify_video/<media id>/pl/<name>.m3u8`.

Run this in the page (the shell usually cannot reach `video.twimg.com`):

```js
const base = 'https://video.twimg.com';
const master = await fetch(MASTER_M3U8_URL).then(r => r.text());
const subUri = master.match(/TYPE=SUBTITLES[^\n]*URI="([^"]+)"/)[1];
const subPl = await fetch(base + subUri).then(r => r.text());
const vttPath = subPl.split('\n').find(l => l && !l.startsWith('#'));
const vtt = await fetch(vttPath.startsWith('http') ? vttPath : base + vttPath).then(r => r.text());
const toSec = t => t.split(':').reduce((a, b) => a * 60 + +b, 0);
const cues = [];
let start = null;
for (const line of vtt.split('\n')) {
  const m = line.match(/^(\d{2}:\d{2}:\d{2})\.\d{3} -->/);
  if (m) { start = toSec(m[1]); continue; }
  if (start !== null && line.trim() && !/WEBVTT|X-TIMESTAMP/.test(line)) {
    cues.push([start, line.replace(/<[^>]+>/g, '').trim()]);
    start = null;
  }
}
window.__cues = cues;
cues.length;
```

Tool results cut off long single strings at about 1,000 characters. Return the transcript as an array of short strings (for example 15-second buckets) in slices, not as one string.

### No captions yet

A newly posted video may have no `TYPE=SUBTITLES` entry for a while. If the same video is on YouTube, open it there, check that its length matches the X video, open the description and click **Show transcript**, then read the segments from the page (`ytd-transcript-segment-renderer` or `transcript-segment-view-model`, each starting with its timestamp). The caption track URL in `ytInitialPlayerResponse` usually returns an empty body, so use the transcript panel. Otherwise ask for a pasted transcript.

## 2. Pick ranges

- Use cue start times as boundaries. A clip is 5 to 60 seconds and at most 30% of the video. Aim for 20 to 60.
- Check the first cue of each range starts a sentence. If it starts mid-sentence, move the start back one second or to the previous cue.
- Look up exact cue times around each boundary before setting them.

## 3. Make a clip draft in the composer

1. Open the composer (`/compose/post`) and click into the text box.
2. Type the caption one line at a time and press Enter between lines (twice for a blank line, if that is the person's style). `document.execCommand('insertText')` with newlines keeps only the last line, so do not paste multi-line text.
3. Press Enter once after the last caption line, never twice, and type `https://x.com/<handle>/status/<status id>/video/1`. X replaces it with an embed that has a **Clip** button. A blank line between the last caption line and the link makes the posted clip show the raw link text above the video.
4. Click **Clip**. Three range sliders appear:
   - `Clip position`: the start of the 60-second window (0 to video length minus 60)
   - `Clip start` and `Clip end`: seconds, limited to that window
5. React ignores a plain `value =` change. Set them like this, in this order, then click **Done**:

```js
const setter = Object.getOwnPropertyDescriptor(HTMLInputElement.prototype, 'value').set;
const set = (label, v) => {
  const i = document.querySelector(`input[aria-label="${label}"]`);
  setter.call(i, String(v));
  i.dispatchEvent(new Event('input', { bubbles: true }));
  i.dispatchEvent(new Event('change', { bubbles: true }));
};
set('Clip position', START); await new Promise(r => setTimeout(r, 600));
set('Clip start', START);    await new Promise(r => setTimeout(r, 400));
set('Clip end', END);
[...document.querySelectorAll('button')].find(b => b.innerText.trim() === 'Done').click();
```

6. Check the embed label now reads "Clip from <name>".
7. Click the composer's **Close** button (in a narrow window it is labelled **Back**), then **Save** in the "Save post?" dialog. Never click Post.

You can also start from the video post itself: Repost (or Reposted) → **Clip video** opens the same editor with the clip already attached.

## 4. Schedule a clip instead of saving a draft

Only when the person chose a posting schedule. After the clip label reads "Clip from":

1. Check the composer says "You're posting for @handle" with the right account if it is a delegate account, and that the character counter is not negative (280 without X Premium; the link counts as 23).
2. Click the composer's `button[aria-label="Schedule post"]`. The dialog has six selects, in this order: month (`1`-`12`), day, year, hour (`1`-`12`), minute (`0`-`59`) and `am`/`pm`. It shows "Will send on ..." and the time zone.
3. Set them the same way as the sliders (native setter, then a `change` event), check the "Will send on" line, click **Confirm**, then click the composer's **Schedule** button (it replaces **Post**).
4. A toast reads "Your post will be sent on ...". The post is listed under Drafts → **Scheduled** (`/compose/post/unsent/scheduled`) with its range as `?t=start,end` on the link.

```js
const d = [...document.querySelectorAll('[role=dialog]')].pop();
const ss = Object.getOwnPropertyDescriptor(HTMLSelectElement.prototype, 'value').set;
const sel = (id, v) => { const s = d.querySelector('#' + id); ss.call(s, String(v)); s.dispatchEvent(new Event('change', { bubbles: true })); };
sel('SELECTOR_1', MONTH); sel('SELECTOR_2', DAY); sel('SELECTOR_3', YEAR);
sel('SELECTOR_4', HOUR); sel('SELECTOR_5', MINUTE); sel('SELECTOR_6', 'am' /* or 'pm' */);
```

The select ids are X's current markup. If they change, find the selects by their Month, Day, Year, Hour, Minute and AM/PM labels.

## 5. Edit an existing draft

Drafts → Unsent posts (`/compose/post/unsent/drafts`) lists each draft as `[data-testid="unsentTweet"]`. The list loads a second or two after the page, so wait for it before deciding a draft is missing. The preview cuts long drafts off with "...", so the `?t=` range may not show in the list even when it is saved. Clicking one reopens it with the caption and the video link (with `?t=start,end`). To change it: select all, delete, retype the caption and the link, click **Clip**, set the range again, then Close → Save. Saving a reopened draft updates it in place. It does not create a copy.

## 6. Known limits

- A saved draft keeps the range as `?t=start,end` on the link, but it reopens as a plain link, not a clip (confirmed 2 December 2026). Before posting, click **Clip** and set the range from the `?t=` numbers again, then check for "Clip from".
- Drafts made on the web app may not show in the phone app. Post them from the web.
- The built-in browser profile may not be signed in to X. Use the browser where the person is signed in.
