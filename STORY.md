# How we tell a story

Read this before writing any Short (weekly run, news runs, new stock). It joins what the owner sent on 29 December 2026 (three talks by people who
study Shorts) with a close look at the animated story channels that grow fastest now. Everything stays true and sourced: YOUTUBE_RULES.md wins.

## The order of a Short

1. **A strange picture and one strange true sentence.** The first picture must already look wrong: a face full of stitches, a man with no shoes on ice.
   No year, no name, no "did you know". The first sentence says what we see, not why.
2. **One hero wants one thing**, and somebody important says no (a coach, a boss, a crowd). A story without a "no" is a fact, not a story.
3. **It gets worse.** Two or three steps, each a new place and a new small joke. Every sentence is something that can be drawn.
4. **The question stays open until the last seconds.** Never explain early. If the viewer already knows the end at half time, move the end.
5. **The last line is the best line**: the person who laughed now does the same thing. No "so next time", no thanks, no "subscribe", nothing after it.

## The topic

- Something everybody already knows + a side nobody expected. "Every goalie wears a mask" is known; "the first one was called a coward" is not.
- It must work for somebody who does not follow the sport. If the sentence needs a rule explained, choose another story.
- Titles say it like a friend: "Everyone Called Him a Coward. Then They Copied Him". True story beats "what if".

## The pace

- About 200 spoken words a minute; 45 to 60 seconds is 150 to 180 words. Short sentences, present tense.
- A new picture every 1.5 to 3 seconds. Change the angle, the distance or the place each time; never the same view twice in a row.
- One emotion per picture, far too big: red face and steam, dizzy stars, sweat.
- A sound on every cut that has a cause in the picture.
- `python3 pipeline/lint.py <script>` before anything else: it names every pose, mood, sound, thing and cue word that does not exist.
- Something stands still for ages: `cobweb` on the screen (`{"x":1080,"y":0,"s":1.5,"ui":1}`) says it without a word. Letters: `envelope`.

## Learning from the numbers

- Two numbers decide: how many stay instead of swiping away, and how long they watch. Low first number: change the first picture and sentence. Good
  first number but short watching: the middle is slow, cut it.
- Change one thing at a time and mark the videos (`"test"` in the script, list in `state/tests.json`), look after a week.
- A Short that stays flat is left alone; the next one is made better. After 20 to 30 flat ones in a row the recipe itself changes, not the title.
- A Short that gets three times the usual views is a door that is open: write three follow-ups within a week, each with the same known thing and a new
  twist, never the same story again.
- Views stop at about 1,000: the topic or the first seconds. At about 10,000: too special for outsiders. At about 30,000: tighten the place where people leave.
