# Shots placed by hand

How the four Shorts of 13 January 2027 were made (`hb-dunk-s2`, `fs-fridge-s2`, `st-juve-s2`, `ni-ashburn-s2`). Use it as a pattern, not as a tool that runs by itself.

- `texts.py`: the four stories in the order of `STORY.md`, one line per scene.
- `lib.py`: `c(x, y, z, distance, yaw, pitch, lens, roll)` is a camera that looks at a point; `mv(a, b, seconds)` moves from one to the other;
  `sh(cue, place, camera, items, sounds, hit)` is one shot. Keep the camera's x inside 300 in an office or a room, or it stands behind the wall.
- `dunk.py`, `fridge.py`, `juve.py`, `ash.py`: the shots. `head.py` writes them into the script (it needs the `-s1` file next to it for cast and sources).
- `see.py out.png n script.json`: stills with the real voice. `PS=.25` (or `.6`, `.9`) draws every shot at that part of its length, `TS=0.05,2` at those seconds.
  It reads the look from `/tmp/w/ch-<channel>.json`: copy `channels/<channel>.json` there first.
- Record the voice first (push the text with one simple picture per scene), then place the shots: the cues need the real word times.
- Do not film people from behind (they are flat), and give the first second its strange picture at once: nothing that still has to open or arrive.

`second/` holds the five of 15 January 2027 (`hb-lin-s2`, `fs-allen-s2`, `st-volcano-s2`, `ni-mitchell-s2`, `ti-kane-s2`), made the same way. Its files expect to lie in `/tmp/directed`.
`pull.py` fetches finished recordings from an own branch, `cut.py tall.png out 12` cuts the tall strip of `see.py` into sheets of 12 pictures a row.

What the second five taught:

- Run `python3 pipeline/lint.py <script>` before looking at stills: it finds poses, moods, sounds and cue words that do not exist.
- A plain pale blue still at the start of a scene in an office or an arena is normal: the film puts a flight over the city there.
- The hero must be recognisable at once: a girl with a cap got long hair, a man called to a phone holds one.
- Look at the last shot at its very end: a seated face slips behind the words when the camera comes close.
