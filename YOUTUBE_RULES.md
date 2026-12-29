# YouTube's rules, and how our channels keep them

Read on 28 December 2026 from support.google.com/youtube. Check a page again before relying on it in a hard case.
`python pipeline/health.py` looks at every channel twice a day (`.github/workflows/health.yml`): videos taken down, limited, blocked.
A channel with a video taken down goes into `state/paused.json` and gets nothing more until someone has looked.

## The biggest risk is how the channels look together, not one story
- Spam policy (answer/2801973): no "many similar videos with minimal changes" made with automation or AI; it also covers networks of channels.
- Monetisation (answer/1311392): never paid are videos that look made from a template, the same situation with the same outcome, little of our own in it.
- So: a different story shape every time, not only a different story. **Shorts are 25 to 59 seconds and have 4 to 10 scenes; no more than
  three Shorts in a row with the same number.** (Until 28 December 601 of 616 had exactly 7.) Shapes: straight story, countdown, one question answered late,
  told backwards, rule and three people who broke it, two lives side by side, one object's journey, one minute in real time, myth and what really happened.
- Never hide that channels belong together, never open a new channel to get around a warning, never put removed content up again:
  that is circumvention and can close every channel. One Google project for our one tool; no second project for more quota.

## Before a script is queued

How to tell it: STORY.md (order, topic, pace, what to do with the numbers).

| Rule (answer/…) | What it means here |
|---|---|
| Misleading titles and pictures (2801973, 9229980) | The title's promise and the picture's scene are in the video, and true |
| Impersonation (2801947), likeness (2801895, 17133929) | Drawn cartoons only, no copied voice, no real person's voice, no invented words in a real person's mouth, no club or game logos |
| AI label (14328491) | Not needed for cartoons that nobody takes for real; the description always says that the voice is AI |
| Harassment (2802268) | Facts about what somebody did in public; never looks, body, family, illness. Nobody under 18 is laughed at |
| Hate (2801939) | No joke about a nation, religion, origin or gender; no stereotype drawings |
| Violence (2802008), criminal groups (9229472) | No blood or dead bodies; attacks are named plainly in the narration itself, never a joke about victims |
| Suicide and eating disorders (2802245) | Not a topic for a Short |
| Dangerous acts (2801964) | Never how it was done (hacks, cheats, pranks, swatting): only that it happened and what it cost |
| Gambling (9229611) | A betting scandal may be told as a scandal. No betting site named, shown or linked, no odds or winnings as something nice, no skin gambling or case opening |
| Drugs, alcohol, guns (9229611, 7667605) | Only where the story needs it, never in title or picture as something good |
| Elections (10835034), misinformation (10834785), health (13813322) | No voting dates or rules, nobody declared too young, foreign or dead without an official source; no health advice |
| Language (10072685) | No swearing; "hell" and "crap" at most, not in a title of a new video |
| Children (2801999) | Channels and videos are "not made for kids"; descriptions say for teens and adults |
| Engagement (3399767), links (9054257) | Ask to subscribe at most, nothing in return for it; links only to the sources |
| Copyright (2814000) | Our own drawings, CC0 music and sounds from `music/` and `assets/sfx-cc0/`. Three strikes close linked channels too |

## The safest choice wins (the owner, 28 December 2026: "remove all risk even if it is 1%")
- `state/shelf.json` lists finished stories that stay off the channels, with the reason. `pipeline/story.py` refuses to queue them.
  Main theme violence, crime, betting, drugs, terror, or an open quarrel between living people: straight to the shelf.
- No kill, dead, hell, bomb, gun, blood or war in a new title or picture when another word tells it too.
- `python3 pipeline/risk.py` lists every waiting script by risky words, worst first. Run it before a week is queued and read the top ones.

## If a warning comes
1. The channel is paused at once (`state/paused.json`), the others go on only if the reason cannot apply to them.
2. Read the mail: which video, which rule. Do not delete the video, do not upload it again.
3. First time is a warning: the short training in Studio lets it run out after 90 days. A wrong decision can be appealed there.
4. Search all scripts for the same thing before the channel goes on. A first strike stops uploads for a week, three in 90 days close the channel.
