# The five sports channels: how a week gets made

Read this first in every planning run, then `content/HOOKS.md` and each channel's `content/<id>/LESSONS.md` if it exists.
RUNBOOK.md describes the three old channels (money, history, hidden). They are closed: never post to them again.
Ten more channels (politics, celebrity, business, chess, five games and sports games) start in groups between 4 January and 1 March 2027: `NEW_CHANNELS.md`.

## The rules since 28 December 2026 (they beat anything older below)

YouTube's own rules and our checklist are in `YOUTUBE_RULES.md`: read it before writing. New Shorts vary in shape: 25 to 59 seconds, 4 to 10 scenes.

Why: YouTube takes ads away from channels that look machine-made, and the owner asked for better animation, more views and no risk with ads.
Sources: https://support.google.com/youtube/answer/1311392 (what is never paid), https://support.google.com/youtube/answer/6162278 (ad-friendly),
https://support.google.com/youtube/answer/2801999 (cartoons and children).

**The words**

- Line 1 is the craziest true thing in 5 to 10 words. **Line 2 is a second shock or the obstacle, never the date, the place or "this is <name>".**
  Our viewers left exactly there. Put the date or place on the screen instead: `"when": "MAY 1999"` on the scene that needs it (small tag, top left).
- A clear story every time: somebody wants something, something is in the way, it turns, it pays off. If the middle can be cut without missing it, cut it.
- Change the shape from day to day on one channel: a mistake that gets worse, a countdown, a mystery with a solution, two rivals, a rule that backfires, a
  person nobody believed. Never two in a row with the same shape or the same kind of ending. No "So next time..." moral at the end more than once a week.
- Somebody is telling this: one short opinion, joke or aside from the storyteller in every video. Facts stay facts.
- Bring the viewer something the source does not say in one line: a sum we made (say it is ours), a comparison, a link between two stories.
- Never the same script, or a light rewrite of it, on two channels.

**What never goes out**: shock for its own sake, animals or children in distress, fake deaths, a person drawn doing what they did not do, advice about money,
health, law or votes. No blood or killing in the thumbnail or the first 7 seconds. No strong swearing in a title. Weapons, alcohol and gambling never next to
anybody under 18. We make cartoons for adults: every upload says "not made for kids", and titles, tags and thumbnails must not look like children's videos.

**The picture**: each channel has its own drawing style (`toon.style` in `channels/<id>.json`, drawn by `assets/hoops/styles.js`), its own voice
(`own_voice`), its own thumbnail backdrop and its own "who makes this" text (`about`, `made`). Never copy one channel's onto another.
Places are 3D (`world.js`, three.js) and a director films every shot longer than about two seconds from several sides by itself. To steer it, on a shot:
`"one": 1` keeps one camera, `"flat": 1` no 3D, `"glide"` / `"dolly"` / `"yaw"` set the move, `"cam": 0` on a person keeps the camera away from the face.
The camera stays back while big (`px` over 290) or low words are up, so they never lie on a face.

**The voices**: `record.yml` runs on every push of a script and every four hours. `publish.py` holds a video back until it is recorded in its channel's own voice.
**The standard is hb-kobe-s1** (1 January 2027; the owner on 29 December: "the standard for all videos"): its look, its pace and its music. `voice.py` plays every
recording at 230 words a minute, pauses included (`PACE`; it was 200, the pace of the Kobe Short, until the owner heard all 15 voices on 29 December and wanted them faster), whatever the speaker's own speed is; nothing has to be set in a script. Something new is a trial: a few
flagged Shorts (`"test"` in the script, a line in `state/tests.json`), never all of them, and `"recording": {"pace": …}` is there for a trial of another pace only. Running now: ten sports Shorts of 2 to 7 January at 200, all others at 230 (`state/tests.json`, group "slow").
Every channel has its own speaker (the owner's choice of 29 December), but all of one kind: deep, firm, serious and fast, like Airball Archives' `narrator`. The names ending in 2
(`terrace2`, `sideline2`, `bleacher2`, `rinkside2` and so on) are that kind; `design.txt` beside each one says how it was described. A new voice must fit that description too.
`publish.py` uses the free spare voice only when less than 26 hours are left. A Short takes minutes, a long video about 45 minutes.
Do not change the words of a file while it is being recorded; after that, delete its `recording` key so it is read again.

**Proof**: keep every script, source list and drawing in this repo. They show how a video was made if YouTube ever asks. Never delete a published video to look cleaner.
If ads are refused or removed, answer within 7 days (the warning) or 21 days (the decision) with a short unlisted video that shows the process.

Since the owner's yes to the sample (see NEW_CHANNELS.md, "Flying shots"): stories open scenes in the stadium itself, so the 3D flight can start there; every
number the viewer should feel becomes something one sees (three Super Bowls of people, not "200,000"); a cut about every two seconds; the last line may stop in the middle
of a sentence that the first line finishes.

## The channels

| id | Channel | Short, US Eastern | Owner's time (UTC+1) | id prefix | mood | Calendar colour |
|---|---|---|---|---|---|---|
| soccer | Stoppage Time Tales | 8:00 am | 2 pm | `st-` | bright | 5 |
| baseball | Ninth Inning Files | 10:00 am | 4 pm | `ni-` | vintage | 11 |
| football | Fourth and Strange | 7:00 pm | 1 am next day | `fs-` | drive | 10 |
| basketball | Airball Archives | 8:00 pm | 2 am next day | `hb-` | tension | 6 |
| hockey | Thin Ice Stories | 9:00 pm | 3 am next day | `ti-` | cold | 7 |

Long videos go out at 3:00 pm Eastern. In summer the owner's times are one hour earlier.
The slots are a test: two channels in the morning, three in the evening, because the studies disagree. Compare after
four weeks of posts and move a channel only on its own numbers.

## Who we make videos for

The owner's rule (23 Dec 2026): aim at viewers in the countries that pay most, and choose what those viewers really watch.
Shorts pay about $0.33 per 1,000 views in the United States, $0.19 in Australia, $0.17 in the United Kingdom, Canada and
Germany, and under $0.01 in India (AIR Media-Tech, Nov 2026, https://air.io/en/monetization/what-rpm-can-you-expect-from-shorts-in-2026).
An American audience does not mean American teams only: soccer fans there follow Europe.

| Channel | Choose | Avoid |
|---|---|---|
| soccer | Premier League, Champions League, La Liga, the big clubs, the World Cup, stars like Messi, Ronaldo, Haaland, Beckham | MLS stories, unless the star is world-famous; a small country only when the story is absurd, one a week at most |
| football | NFL: Super Bowls, famous teams (Cowboys, Chiefs, Patriots, Packers, Steelers) and famous names | college stories more than once a week |
| basketball | NBA: LeBron, Curry, Jordan, Kobe, Shaq, Jokic, Wembanyama; Lakers, Celtics, Bulls, Warriors | teams and names only experts know |
| baseball | MLB: World Series, Yankees, Dodgers, Red Sox, Cubs, Ohtani, Babe Ruth | minor leagues, unless the record is the whole story |
| hockey | NHL and the Stanley Cup, Gretzky, Crosby, Ovechkin, the Canadian teams, the Olympics | leagues below the NHL |

At least 5 of the 7 Shorts a week carry a name a casual fan knows, in the title or the first two lines. The other 2 may be about
nobodies when the hook works without any name ("A prisoner on a tractor decided an NFL game"). Big name + unknown true story
beats unknown name + unknown story. Compare the two groups in LESSONS.md after two weeks and follow the numbers.

## What the owner asked for

- One Short a day on each channel from 23 December 2026, and (25 December 2026) one long video a week on each channel from
  4 January 2027: basketball Monday, hockey Tuesday, football Wednesday, soccer Friday, baseball Sunday. That was the approval;
  do not ask again.
- One of the seven Shorts a week on every channel is about something new in that sport this month (24 Dec 2026): the News Short, every
  Monday from 4 January 2027 (the owner moved it from Saturday on 25 December). A run of its own makes it every Saturday morning, so no
  story goes on a Monday. The other six are free choice, true stories as before.
- Crazy hooks, funny animation. On 28 December 2026 they asked for much better animation, a different voice and different characters on every channel.
- Free only. Nothing that costs money, runs on credits or expires. Never copy a real person's voice.
- Never publish what they have said no to. Secrets stay in GitHub secrets, and private stats stay out of this public repo.

## The week, step by step

1. **Health.** `python3 pipeline/story.py week <last Monday>` and `state/published.json`: did everything go out? Read failed
   `publish` and `record` runs (`gh api repos/bilelmajdoubbilel-svg/yt-factory/actions/runs`) and fix the cause first.
2. **Learn.** `python3 pipeline/learn.py`. Write one dated line per channel in `content/<id>/LESSONS.md`: what beat that
   channel's own median and why. Under 5 posts, say it is too early and change nothing. Tests that wait to be read: every `state/tests*.json`
   whose `check` date is this week (`state/tests-directed.json`: Thursday 21 January).
3. **Choose stories.** Fill every empty day of each channel up to the Tuesday 12 days after the run (Thursday runs cover Wednesday
   to Tuesday), and first any gap before that. The test: can you say the craziest true thing in under 10 words, and would a
   person who does not follow the sport still want to know why? Tie one or two to that week's real events (playoffs, drafts,
   anniversaries). Never repeat a story: look in `content/<id>/` first.
4. **Check facts.** Open at least one solid page per story (Wikipedia page, league site, newspaper, SABR, Hall of Fame) and
   copy the exact address into `sources` with what it proves. Never write an address from memory. If two sources
   disagree, say "about" or leave it out. No rumours, nothing about private life, no quote you did not read.
5. **Write** `content/<id>/<slug>/<prefix><name>-s1.json` (format below), 90 to 130 spoken words, 35 to 55 seconds.
6. **Look.** First `python3 pipeline/lint.py <files>` (a few seconds: finds poses, sounds, things and cue words that do not exist; without a file it checks
   every script, and the last line must say 0 with a problem). Then `python3 pipeline/story.py check <files>`, two scripts at a time, then open `build/sheets/<id>.png`. Fix faces hidden by bubbles,
   words running off paper, anything behind the captions, empty frames, a first frame that does not show the hook. Write the `thumbnail` and look at it too (see Thumbnails).
7. **Queue** `python3 pipeline/story.py queue <id> <name>=<date> ...`, commit, push to main. The `record` workflow adds the
   voice (one job per channel, about 7 minutes per Short) and pushes "Record new scripts".
   Once a script is recorded, changing its words needs a new recording: delete its `recording` key.
8. **Calendar.** One event per video at its posting time (time zone America/New_York), title `<Channel>: <title>` without #shorts,
   10 minutes, free, no reminders, colour above. Update the planned events instead of adding second ones.
9. **Tell the owner** in one short message: next week's titles by channel, what worked, anything only they can do.

Uploads happen 2 days ahead (`publish.yml`, five timers a day, the main one 12:17 UTC; `nudge.yml` starts a run when none began for 7 hours, private until the slot), so a video must be on main,
recorded, before 12:17 UTC two days before its date. Aim to stay 14 days ahead. A channel posts only while `channels/<id>.json` says `"ready": true`.

## The News Short (every Monday, all five channels)

One Short a week on each channel tells the biggest thing that is happening in that sport right now, for someone who does not follow it.
The Saturday run writes all five; they are uploaded by Sunday evening and go out on Monday. Leave Mondays empty when filling the weeks ahead.

- **Find it**: one extended web search per sport ("<league> news <month> <year> record", "first time since", "banned", "bottom", "verdict"), then
  open two solid pages (league site, ESPN, Sky, BBC, AP, Hall of Fame). Take the news with a famous name or club and a fact that sounds
  impossible: "Man United are last at Christmas. The last time was 1936." Not a score, not a transfer rumour, not an injury update.
- **It must still be true on Monday.** Give the date or tie it to a moment ("at Christmas", "when he said it"), never "today" or "right now" for a table or
  a count that moves. Look for games between Saturday and Monday that could undo it.
- **Accusations**: only what an official body decided, in its words, with "the club says it did nothing wrong" and "the appeal is open" in the
  Short itself. Never guess a punishment; list what the rules allow. Nothing about a player's health, family, arrest or private life.
- **Shape**: the news in the first line, the old story that makes it bigger (last time, who held the record), the number that shocks, what happens
  next, and a last line that runs into the first. No "breaking", no news-reader voice.
- File `content/<id>/news-<slug>/<prefix><name>-s1.json`, summary says "as of <date>". Copy the layout of `content/soccer/news-united-bottom`.
- **No news Short for a channel?** Leave the Monday empty: `pipeline/publish.py` fills it about a day before with the next story of
  `content/<id>/reserve.json` (timeless Shorts without a date). Keep at least two in every reserve:
  `python3 pipeline/story.py reserve <id> <name> ...`. The Thursday planning run counts them and refills.
- Compare them with the story Shorts in LESSONS.md: they may start faster and die sooner.

## Long videos (16:9, 8 to 12 minutes)

Why they matter: from 1 February 2027 a new channel needs 8,000 watch hours in a year, or 20 million Shorts views in
90 days, to earn. Turn the Short that did best into the long one: the same story with the before, the after and two
related stories. Copy the layout of the first one, `content/basketball/granny-shot/hb-granny-l1.json`. Same storyteller and
script format as a Short (below), with these differences:

- `"format": "long"`, name ends in `-l1`, queue it with the same `queue` command. 1,300 to 1,900 spoken words, 25 to 50 scenes,
  80 to 100 shots of 2 to 8 seconds. The title is 45 to 65 characters, has no hashtag, and does not give the answer away.
- **Structure**: the hook in 25 seconds (the impossible picture, the question, one promise of what is coming), then 7 or 8 chapters.
  A scene that opens a chapter has `"chapter": "Granny style"`; `intro_chapter` at the top names the part before the first one. The robot
  writes them into the description. Each chapter ends on a new question. Say the twist about halfway, not at the end.
- **Music**: written for each video by `pipeline/score.py` (see "Own music" in NEW_CHANNELS.md), a new part with every chapter. The old `"score"` moods
  only count when the instruments are missing.
- **Picture**: 1920x1080. With the default camera x from -1300 to 1300 is visible, y from -1190 to 60. Fill the width: two or three people and a
  thing, or one person beside a big board. Big words still go at y -1100, captions are at the bottom (keep feet and words out of the
  lowest 60 px). Pictures inside a `tv` or a `thought` keep the upright frame of a Short.
- `python3 pipeline/story.py check <file>` takes 3 to 4 minutes, writes numbered sheets with the scene and shot on every still, and names the
  shots that are too long or too short. Look at every sheet.
- The recording takes about 2 hours, so push the script two days earlier than a Short. Pictures and thumbnail can still change
  afterwards, but wait until "Record new scripts" is on main before pushing the same file again: the robot writes into it.
- 12 to 20 sources: every number, date and quote. Label our own sums as ours ("our math").

## Script format

```json
{"format": "short", "channel": "hockey", "mood": "cold", "id": "ti-x-s1", "title": "... #shorts", "summary": "...",
 "tags": [], "sources": ["what it proves (site): https://..."],
 "cast": {"mark": {"base": "prisoner", "num": "9", "skin": 1}},
 "scenes": [{"type": "toon", "narration": "In {1982|nineteen eighty-two}, ...", "shots": [
   {"bg": "gridiron snow grey", "cam": [0, -640, 1.0], "hit": "tractor", "items": [
     ["mark", {"x": -200, "s": 1, "pose": [[0, "stand"], ["tractor", "shrug"]], "face": "smug"}],
     ["text", {"s": "4:45 LEFT", "y": -1100, "px": 170, "col": "cap", "at": "tractor", "pop": 1}]]},
   {"at": "and", "bg": "plain", "items": []}]}]}
```

- `{shown|spoken}`: the caption shows the left side, the voice reads the right side. Always do this for numbers.
- **Times** are seconds after the shot starts, or a cue: `"word"`, `"word+.2"`, `"word#2"` (second time it is said), `"end"`, `"start"`. A cue is
  a word as SHOWN in that scene, lower case, no punctuation. Every shot after the first needs `at`, in spoken order.
- **Any number can move**: `"x": [[0, -400], ["runs", 200]]`. Poses, faces and words step the same way. A `num` slides from key to key; add `"hold": 1`
  when the voice counts out loud ("Two. Three. Four."), so it jumps on each word.
- **Shot**: `bg`, `cam` [x, y, zoom] (default [0, -640, .9]; close talk [0, -720, 1.05]), `hit` (camera punch on a cue), `snd` [[name, time, volume]], `items`.
- **Common to every item**: x, y (0 is the ground, up is negative, a man at s 1 is 880 tall), s, r, flip, at, to, pop, drop, slide "l"/"r",
  shake [cue, size, seconds], sway, bob, trail, spin, sil. `fly`: [t0, t1, [x, y], [x, y], height] or a list of them.
- **Words** use `z` for size, `px` for letters, `col` cap / good / bad / ink / hex. At most 3 words on screen.
- **Places**: arena gridiron diamond pitch rink room factory street road river pool sea (`isle`) plain dark, plus the words snow window panels lockers outdoor empty flash
  day dusk night grey morning. Or an object: `{"place": "room", "wall": "#5A4630", "lockers": "#7A1319"}`.
- **Things**: ball (kind football / baseball / puck / soccer / hoops / beach / record) bat posts goal cup wcup trophy coin clock calendar paper sign phone bill jar bucket tractor car plane
  fire (w h v, `glow` 0 on thumbnails) smoke (h wind) bolt sofa tent cliff (w h) manor (lit hot burnt) shirt (col stripes num nr badge) camera lineflag fist (sleeve) can (trash can, hits) screen (view broken stand) signs (catcher's fingers, n) wave (sound picture, peaks from till) bus (col stripe lit label roll) flag (kind cz sk ca us, pole) candle (lit cue, h) choco (open cue shows a letter, label) booth (phone booth) octopus dog goat bird nessie boot taco parcel firework light card bubble thought arrow map gear pins plates table bars whistle cross check board tally text num stamp (x, y on the screen: 540, 400 is the top middle) tv split rays glow
  house tree bed crowd mitt door patch stage hoop group book (open, with `rows`) pinball (its words in `s`, size in `z`) shades (sunglasses) rat (`dead`) pig shark (fin) fridge truck (words in `label`, `lights`) lasagne (`bad`) cabbage cake flybat (`dead`) fence (`w`, `h`) ring (a champion's ring; x, y is its middle) microwave bear trumpet dome (a stadium with a roof) mug ropes (a wrestling or boxing ring) planet shards (flying glass, `from` a cue, or `u` seconds after the crash in a thumbnail) water (covers everything below its y: put it after a swimmer). `hoop` takes `broken`: the cue on which its glass breaks. Weather and effects: snow rain fog confetti dark flash tint static.
- More places and things (summits, courts, offices, game finals, chess, flags of 29 countries) are listed in `NEW_CHANNELS.md`.
- **Poses**: stand hips cheer arms point up down sad think shrug wave run walk crouch sit kneel hold lift read windup cock throw bat swing follow kickback kick dive lie phone
  yell cover eyes cross skate slap shoot goalie keeper push shiver scrub grab, dip then toss (the underhand free throw). **Faces**: flat happy smug sad shock angry yell worry shy tired sleep focus hurt.
- **Wardrobe** (`assets/hoops/cast.json`, use directly or as a `base`): fb- old- bb- hk- goalie- sc- bk- colours, keeper, umpire, ref, sc-ref, bk-ref, suit, suit-brown,
  coach, worker, prisoner, guard, cop, doctor, man, man2, woman, kid. Skin 0 to 5, hairc 0 to 5, or a colour.
- **Sounds**: crack kick puck whistle ring skate boom crowd, and `cc0:<file name>` from `assets/sfx-cc0`.
- Copy the layout of a finished one: `content/hockey/six-overtimes`, `content/football/heidi-game`, `content/soccer/149-own-goals`.

## The new look (on for all 15 channels since 29 December 2026)

Switched on per channel in `channels/<id>.json` under `toon`; the same fields in a script's own `draw` win for that one video.

- `fly`: short flights through a real 3D scene (`pipeline/fly`; when they fail, the same video is made without them). `kit`: the sounds in `assets/sfx-kit`.
  `real`: recorded instruments for the music (`assets/banks.json`, our own copy in the release `sound-banks-v1`; without them the band plays simple sounds).
- `draw`: `free` a real 3D camera that picks a new angle for every shot; `hs` size of the heads; `body`, `limb` size of bodies and limbs; `eyes` size of the eyes;
  `cap` [words, letters, size] how many words a caption shows (Shorts only); `hard` straight cuts without a graphic; `nohook` no headline over the first shot.
- The camera works by itself: closer when little is in the picture, further away when a board or a sign has to be read, never a face close-up while a board hangs.
  A shot with `split` keeps the old flat camera.
- **A shot can place the camera itself**: `"eye": [x, y, z, lookX, lookY, lookZ, lens, roll]` (y up, the cast stands at z 0), or keyed `[[0, A], [2.4, B]]`.
  Use it on two or three shots of a story: from below for power, from above for "he is alone", low between the legs, over a shoulder. An item may have `"dz"`, its depth.
- **Feelings**: a person takes `"fx"`: steam, red, purple, stars, sweat, shockline, gloom, joined with + or keyed. `"marks"`: stitches, plaster, nose.
  With `mood` in `draw` (every channel but politics) a new angry, shocked or worried face shows steam, lines or sweat for a moment by itself, on one person at a time;
  `"fx": 0` on a person switches it off. Pain and grief never get an effect.
- New props: `gmask` (a goalie mask), `burst`, `sportscar` (`col`, `go`). `elevator` (`open`, `shut`, `n`), `stretcher`.
  Examples with every shot placed by hand: `content/hockey/coward/ti-coward-s1.json` and the four `-s2.json` of 13 January (dunk, fridge, juve, ashburn);
  how they were written: `pipeline/fly/sample/`. How a story is told: `STORY.md`.

## Thumbnails

Every script has a `"thumbnail"`, Shorts too. It is drawn by `assets/hoops/thumb.js` from the same people, poses and props as the video, so
nothing is bought, generated by a paid service or able to expire. After each upload `pipeline/set_thumbs.py` waits until YouTube has processed the
video and sends the picture (1080x1920 for a Short, 1280x720 for a long video); `state/thumbs-<channel>.json` remembers it. After changing the
thumbnail of an uploaded video, start the `thumbs` workflow.

`{"words": [["36 OUTS", "white"], ["LOST!", "red"]], "place": "diamond night", "colors": ["#E0352F", "#4A0810"], "items": [["haddix", {"x": 0, "pose": "omg", "face": "scream"}]]}`

- `words`: one or two lines, four words at most: `[text, white | yellow | red | green, share of the width]`. They add to the title and never repeat
  its sentence: the title tells, the picture asks ("ME FOR ME?!"). They must be true, like everything else.
- `items` as in a shot. Visible: x -280 to 300, y -870 (under the words) to -270. One person at x 0 or two at -160 and 190, bust up. `cam` moves the view.
- One big feeling per picture: `"pose": "omg"` with `"face": "scream"` (made for thumbnails), `smug`, `worry`, `tired`, `angry`. Plus one thing that tells the story.
- `back`: items without the white edge (fireworks, light). `place`: a blurred place behind the light. `colors`: bright middle, dark edge; change
  them from day to day so the channel page is not one colour.
- Look: `python3 pipeline/thumb.py sheet /tmp/t.png <scripts>` (add `--wide` for the long-video shape). It also shows phone size: if you cannot read
  the words and the feeling there, make it simpler.

## Layout rules learned the hard way

- Shorts hide things at the top 220 px, the right 150 px and the bottom 420 px. Captions sit at about y 1450, so nothing
  important below y -100 in the middle of the picture.
- Big words go at y -1100. A scoreboard goes at y -920 with people at s .92. A bubble goes at y -1110 with cam y -720.
- The first frame shows the impossible picture, not a man standing still. The last shot is the first shot again, and the last
  line runs into the first line.
- `stamp` is placed on the screen, not in the scene (x 540, y 830 is the middle). An apostrophe in a comment of `toon.js` breaks the thumbnails.
- Logos, team names on shirts and real faces are never drawn. Colours and numbers are enough.

## Story bank (facts not all checked yet)

David Ayres the emergency goalie; Jacques Plante's mask; Muggsy Bogues blocks Patrick Ewing; the college dunk ban; the erased Super Bowl I
tapes; the Ice Bowl; the Euro 1968 coin toss; the World Cup hidden in a shoebox; the fastest red card; the referee who sent himself
off; the Stanley Cup used as a flower pot; Zaire's free kick in 1974.

Big names, little-known stories (check every fact before use):
- soccer: Messi's first contract on a napkin; the beach ball that beat Liverpool; Ali Dia, the fake who played in the Premier League;
  Leicester at 5000 to 1; the Champions League final Liverpool won from three goals down; Haaland's nine goals in one game.
- football: Tom Brady picked 199th; Kurt Warner stacking shelves before the Super Bowl; the Cowboys player who celebrated too early;
  the Super Bowl blackout; the crowd that shook the ground in Seattle.
- basketball: Jokic drafted during a taco advert; Shaq's only three-pointer; Curry's ankles; the draft pick before Jordan;
  Kobe traded on draft night; LeBron's block in Game 7.
- baseball: Randy Johnson and the bird; Bobby Bonilla paid every July; Babe Ruth sold; the fan and the Cubs foul ball; Ohtani the pitcher.
- hockey: Gretzky traded; the Miracle on Ice team; Ovechkin and the goal record; the goalie who scored; the Cup at the bottom of a pool.
