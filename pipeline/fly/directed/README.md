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

`third/` holds the six of 5 and 6 January 2027 (`bo-crab-s2`, `bo-ticket-s2`, `mr-deepblue-s2`, `mr-toilet-s2`, `bc-final-s2`, `bc-gran-s2`),
`fourth/` the six of 7 and 8 January (`bo-coke-s2`, `bo-google-s2`, `mr-chair-s2`, `mr-jeans-s2`, `bc-job-s2`, `bc-quit-s2`). In `fourth/`,
`common.py` has the short forms every story uses, and `thumbs.py` the thumbnails (run it after the last save, saving writes the old picture back).

What these twelve taught:

- `fake_rec.py <id>` puts a silent stand-in at 200 words a minute next to the script, so the pictures can be placed and looked at while the real voice
  is still being recorded. `pull.py` replaces it; delete the `*.fake.*` files before committing.
- In a close shot use a pose that keeps the head in place (`cross`, `stand`, `hips`, `cover`, `arms`): `push`, `run` and `grab` lean out of the picture.
- Big letters: 11 characters fit at `px` 140 to 160, 6 characters at 250. A stamp on a sheet of paper fits up to about `px` 96 for two words.
- `sea` is open water: put a `palm` (it stands on its own sand) behind people who are at the beach.
- Things that leave (a car that vanishes, a server that falls) need their cue on the word that says so, not one word earlier: the shot starts with the thing still there.
- There is no evening light (`dusk`), a chess piece moves with `move`, mirrored cars need a number that reads the same both ways (8, 0).

`fifth/` holds the six of 9 and 10 January (`bo-jet-s2`, `bo-hoover-s2`, `mr-turk-s2`, `mr-sisters-s2`, `bc-nopass-s2`, `bc-clown-s2`). `one.py <script> <out.png> <seconds...>`
draws single large stills of a finished story. What these six taught:

- A `sign` stands on its post only if `y` is minus the length of the post (`y:-420, post:420`); at `y:0` the board lies on the road behind the words.
- `to` and `a` are timing and transparency for every thing, so words need other names: a `cheque` takes `payee`, a `belt` without words leaves `a` out.
- When `s` is the words of a thing (`pcards`, `monitor` with `show:'words'`, `text`), its size is `z`.
- Millions fit at `px` 165 (7 digits), 150 (8 digits), 118 (9 digits). Seven cars stand two by two behind each other, not side by side.
- Napoleon, a champion or a boss needs no name on the picture: a hat, a trophy or a tie says it.

`sixth/` holds the two spares of 31 December 2026 (`sc-butter-s1`, `bg-teacher-s1`). Its files expect to lie in `/tmp/w/d9`. What these two taught:

- `hold` stays in the hands for the whole shot, `to` does not end it: leave it out of shots where the hands go to the face.
- `podium` is a speaker's desk. Winners' steps are three `stage` boxes (they draw upwards from `y`, a person stands on one at minus its height).
- Cue words like "a", "the", "they" often come earlier in the scene: use `the#2`.
- In the Dota 2 letters 16 characters fit at `px` 104, 8 or 9 at 160.
- `sportscar` (`col`, `go`) is a low car for prizes and rich owners.

`seventh/` holds Monday's newest stories of 4 January 2027 (`bo-pluto-s1`, `mr-sitter-s1`, `bc-gta-s1`). Its files expect to lie in `/tmp/w/d10`. What these three taught:

- A scoreboard (`board`) takes `v` for the number and `label` for the words above it, never `s`; `hang:0` leaves the ropes out.
- The `dog` looks to the right with its head at the right end: put its `x` left of the middle in close shots and thumbnails.
- Grey hair `hv:3` looks like a crown, take `hv:1`.
- A sign beside a face in a close shot fits at `px` 112 for four characters ("2:28").
- "he", "and", "so" come back many times in one scene: count them (`he#3`) or lint says the shots are out of order.
