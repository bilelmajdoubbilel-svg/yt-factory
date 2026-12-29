# The ten newer channels

**Start plan (the owner's choice of 28 December 2026, "three first, then two every two weeks", with "remove all risk"):**
Billion Oops, Mad Rook and Broken Controller on 4 January 2027; Jungle Diff and Storm Circle on 18 January; One Tap and Buyback
Ghost on 1 February; Eco Round and Star Receipts on 15 February; Red Phone on 1 March (the most sensitive subjects last, when the
others have a clean record). `"start"` in channels/<id>.json holds the day; `publish.py` keeps a new channel back as long as any
channel is in state/paused.json. When a start is missed, move that channel's queue (and every later start) by two weeks.

Everything in `SPORTS.md` (the rules since 28 December, script format, drawing, layout, thumbnails, hooks, weekly steps) is valid here too. This file says only what is
different. `channels/<id>.json` holds each channel's settings. `"ready": false` means: it is recorded, but nothing is uploaded.

YouTube's rules and our checklist: `YOUTUBE_RULES.md`, read it before writing.

## The channels

| id | Channel | Short, US Eastern | Owner's time (UTC+1) | id prefix | mood | Calendar colour | Host |
|---|---|---|---|---|---|---|---|
| politics | Red Phone | 7:00 am | 1 pm | `rp-` | tension | 9 | red rotary phone |
| chess | Mad Rook | 11:00 am | 5 pm | `mr-` | vintage | 8 | rook with a broken crown |
| business | Billion Oops | 12:00 pm | 6 pm | `bo-` | drive | 2 | cracked piggy bank |
| dota2 | Buyback Ghost | 1:00 pm | 7 pm | `bg-` | tension | 4 | ghost with a gold coin |
| cs2 | Eco Round | 2:00 pm | 8 pm | `er-` | drive | 6 | computer mouse in camo |
| lol | Jungle Diff | 3:00 pm | 9 pm | `jd-` | bright | 5 | bush with an explorer hat |
| fortnite | Storm Circle | 4:00 pm | 10 pm | `sc-` | bright | 3 | purple storm cloud |
| sportsgames | Broken Controller | 5:00 pm | 11 pm | `bc-` | drive | 11 | angry gamepad |
| valorant | One Tap | 6:00 pm | midnight | `ot-` | cold | 1 | pink target |
| celebrity | Star Receipts | 7:00 pm | 1 am next day | `sr-` | bright | 4 | receipt with star glasses |

Shorts only for now, one a day. No long videos until a channel's own numbers show what its viewers like.

## What the owner asked for (26 December 2026)

- Daily Shorts; every Monday the newest interesting story. Celebrity: mostly news, sometimes a story. Politics: mostly the important news of the
  last weeks (Israel and Palestine, Europe, Russia, China, the United States), the rest stories. 
- Channel names are two words.
- A channel goes live only after the owner has made it, its token passes `check-tokens`, and they have said yes to its first video.

## What to choose

| Channel | Choose | Avoid |
|---|---|---|
| politics | the week's biggest decision, summit, vote, deal or court ruling, told through one strange true detail; Cold War and border stories | opinion, "who is right", polls as facts, anything only one side reports |
| celebrity | news about names everybody knows, confirmed by the person, a court or two solid outlets; true old stories (Nicolas Cage's dinosaur) | rumours, "sources say", health, children, relationships nobody announced, looks and bodies |
| business | brands Americans grew up with, a number that shocks, a decision that looked clever | money advice, share tips, accusations no court has decided |
| chess | Carlsen, Niemann, Nakamura, Fischer, Kasparov, Botez; feuds and odd moments | move notation nobody can follow; one position at most |
| fortnite, lol, cs2, valorant, dota2 | world finals, famous players, bans, miracles, prize money; explain the game in one plain sentence | skin gambling, betting sites, leaks, private life of players, minors by name unless they are public champions |
| sportsgames | EA FC, NBA 2K, F1 sim racing: gamers who became real pros, famous people playing, glitches | gambling with packs as something fun |

At least 5 of 7 carry a name a casual fan knows. A viewer who has never played must understand the story.

## Rules for news about real people and politics

- Every line rests on a page that was opened, with its address in `sources`. A claim is said as a claim: who said it, where, on which day.
- Politics takes no side. Two sides disagree: give both in the same breath, in the same tone. No jokes about victims, no blood, no weapons
  as fun. War news is calm: what was decided, what happens next. No heroes, no villains, no nicknames.
- The cartoon of a real person is a plain figure with the right clothes and hair, never an insulting drawing, never a scene that did not happen shown
  as if it did. No invented quotes in bubbles or on thumbnails: a bubble holds real words from a source or a sound ("?!").
- Celebrity: accused is not guilty. Say what the police, the court or the person said. Deaths and illness only when the family or an official said so, no jokes.
- Say "as of <date>" in the summary, and give the date or a fixed moment in the video when it can change.
- Look again on the day before it goes out: is it still true? If not, take it out and let the reserve fill the day.

## Rules for the games

- Own drawings only: no game footage, maps, logos, characters, weapons skins, no map or champion copied. A monitor shows our own simple shapes.
- The notice each company asks for is in `channels/<id>.json` `"notice"` and is added to every description.
- Never "official", never the game's name in the channel's name or picture.

## New things to draw (all channels may use them)

Words go in `s`, the size then goes in `z`. y 0 is the ground unless "middle" is said.

- Places: `hall` (columns, curtain, red runner: summits; `wall` `carpet`), `court`, `office` (`time`), `carpet` (red carpet, flashes), `esport` (final on stage; `cols`
  [left, right], `screen` 0), `den` (a gamer's room; `led`), `chesshall`, `desert`, `track`.
- Politics: podium (label, mics 0) flag (y is its lower edge, the pole goes 420 down; kinds us gb fr de it ie be nl ru ua pl es hu ir in il ps cn jp kr eu un tr dk se ch su white cz sk ca)
  globe (middle) redphone (ring, up) capitol (dome 0, label) gavel (hit) ballot (at) scales (tilt) tank rocket (on) heli ship.
- Stars: mic star (s) award clapper (s) record (middle) dinoskull. Business: chart (pts 0..1, from, till; middle) store (label, closed, stripe) vhs moneybag safe (open, gold)
  laptop (s) soda bottle (s) shrimp.
- Chess: chessman (kind k q r b n p, col, cracked) chessboard (middle; `pos` {"e4": "P"}, `move` [[cue, "e2", "e4"]], `hl`) chair yogurt robot server (label).
- Added on 27 December: hotdog crab suitcase sandwich hook proto stock ingots; automaton toilet bug bicorne fountain; scar emu cat sword pcards teletype gconsole tube brick;
  cessna dress rock guitar basil radar wings kepi peak gown; loot pccard xhair wall2 crystal steps smart (a phone). Flags also az rs ca cz id eg iq jo sa qa th au nz cu.
  `calendar` takes `top` and `big`, `coin` takes `a` ("$").
- Added on 28 December: place `farm` (wheat, a fence, a barn; `crop` "grass", `time`); spider (a metal one) sax (middle) cheque (middle; `to` `a` amount `d` date)
  bstone (a border stone; `a` the year) castle cod (a fish; middle). `chart` pts are evenly spaced heights, never pairs: `[.07, .45, .85, 1]`.
  `"sil": true` on a person draws a flat dark shadow: use it for a private person, a child, or somebody nobody can identify.
- Added on 28 December, evening: gift coal mtrap (a mouse trap) tile (a letter tile; `a` `px`) hen dragon (happy, up) manatee medal (`kind` gold silver bronze, `a`)
  cereal (a box; `a` "OBAMA|O'S") sub (a submarine; `a`) candy (`n` `gap` `cols` `pile`) alien (`yum`) roundcar (`go`) gravy hippo (`up` 0..1, `sad`, `mud`)
  jack boxglove sack (`a`); pongbox (our own first arcade box; `off`, `full` 0..1 coins) cartr (a cartridge; `a` `broken` `happy` `lab`) hammer (`hit` cue)
  weeds (`n` `gap`, `gone` cue). stock is a NASCAR car, racer an open wheel car, car an old family car: never mix them up.
  A person with `"glasses": 2` wears a red blindfold. Things turn with `r` (degrees, key frames allowed); `rot` does nothing.
  `{"place": "track", "empty": 1}` (also arena and the stadiums) shows empty stands: an empty place needs empty seats.
- What the robot does by itself in every film since 28 December (nothing to write in a script, a script's own word always wins):
  haircuts and clothes (`dress()` in look_hoops.py; own choice: `"hv"` 0 to 6, `"top"` hoodie jacket shirt stripes vest knit pocket or "", `"back2"` pony bob; stories from
  before 1965 get shirts and waistcoats; give the same person in two outfits the same `skin` and `hairc`, then the hair stays the same);
  gestures in several versions, always moving (`"act": 1..4` picks one, `"act": 0` is the still pose); three real camera sizes in a long shot (wide, closer, face);
  a headline of the thumbnail's words from the first frame until the first big word of scene 1 (`"hook": 0` in the script leaves it out).
  So the thumbnail's words are now also the first thing a viewer reads: they must be a hook, in two short lines, and must not repeat the first big word.
- `"sil": true` belongs on the thing in the scene, not in the cast.
- `paper` with no words and every thing that carries words is sized with `z`, not `s`.
- **Pace**: every recording is played at 230 words a minute by `voice.py` (`PACE`), a little faster than hb-kobe-s1, as the owner asked on 29 December (SPORTS.md, "The voices").
- Own music (since 28 December): `pipeline/score.py` writes a new piece for every video, played by the free sound font FluidR3_GM (MIT licence).
  `toon.music.band` is the channel's band (BANDS in that file); keys, chords, grooves, tune and tempo come from the video's id. The piece knows the scenes:
  held breath under the hook, beat drops with scene 2, two beats of silence before the turn, whole band on the turn, last chord leads back to the start.
  `"turn": 4` in a script names the scene of the turn (counted from 0); without it about two thirds in. `tracks` is only the fallback without the font.
  Musical cues (`cc0:success-*`, `cc0:stinger-*`) are played by the same instruments in the right key. Try one: `python3 pipeline/score.py ragtime /tmp/x.wav`.
- Own cuts: `toon.cuts`, three or four sounds of `assets/sfx-cc0` per channel. Music sits 17 dB under the speech, 9 dB in the pauses.
- Recorded instruments (`"real": 1` in `toon`): double bass, finger bass, piano, nylon guitar, plucked strings, harp, steel drum, world percussion and a big drum kit
  take the place of the simple sounds, as loud as those (RECORDED in score.py). Files and credits: `assets/banks.json`; `pipeline/banks.py <channel>` fetches them
  (own copy in the release `sound-banks-v1`). A missing file never stops a video, the simple sound plays.
- Sound kit (`"kit": 1` in `toon`): 43 sounds of wyzowl/sfx-kit (CC0) in `assets/sfx-kit`. `sounds.json` says which moment inside a sound belongs on the picture.
  It adds soft whooshes to cuts and flights, a rise and a boom at the turn, landings for big words and numbers, and air pulled back into the first picture at the end.

## Flying shots (real 3D, `pipeline/fly`)

- `"fly": 1` in `toon`: every story gets two or three flights by itself (`auto.py`): a scene that opens in a stadium, a rink, an arena, a games hall, on a street, in an
  office or among chess boards starts with about a second and a half in the air, then the shot as written begins. Teams wear the colours of the scene's first two people,
  stories before 1955 get old stands and flat caps. Which way through the air follows from the video's id. A script with `"fly": 0` gets none.
- Write scenes for it: open a scene in the place itself (`"bg": "pitch"`), give the first two seconds to words that work over a wide view, and let the first
  thing that pops up come after that. Best: the scene with the `when` tag and the turn.
- An own flight, when the story has a crowd, a field or a city as its star: `"fly": {...}` instead of `"bg"` in a shot. All settings: top of `pipeline/fly/fly.py`.
  Every big number may become a thing one sees: people streaming on the field (`flood`), a free circle in a crowd (`clear`), empty stands (`full`), a real chess
  position (`fen`). Look first: `python3 -c "..."` with `fly.draw(fly.spec({...}, 1), folder, [270, 480], 0, 1)` makes one small picture in a second.
- Money: when a sum of 250,000 dollars or more pops up as a `text` or ends a `num` counter ("$5,900,000", "$12 BILLION"), the picture cuts for about 1.7 seconds to
  that sum as a true-to-size pile of $1 bills with people beside it (`auto.money`), once in a Short, twice in a long video, never in the first scene and never in
  stories before 1955. Let the sum appear at least 1.3 seconds before the next shot. A script with `"pile": 0` gets none (other currencies, sums that hurt people).
- Cost: about one second per picture on GitHub's machine, so two or three flights add two to three minutes. No more than about 12 seconds of flight in a Short.
- Places: soccer, football, baseball, basketball, hockey, stage (games hall), city, city with `"low": 1` (a town of houses and gardens), chess. The towers appear only
  when the `when` tag names a city that has them or no place at all; every other place gets the town. `pitch` outside the soccer and games channels is just a green field: no flight. No real club's stadium, badge or colours on purpose.
- Games: monitor (show aim win lose grid chart chat off, or words in `s`) keyboard pcmouse gamepad (buzz; middle) gchair chest (open) stormring hole racer (num, roll). Hat `headset`.

## The runs

| When (owner's time) | What |
|---|---|
| Monday, Wednesday, Friday morning | celebrity and politics news for the next two or three days |
| Saturday morning | Monday's news Short for the five sports channels |
| Sunday morning | Monday's newest story for business, chess, fortnite, lol, cs2, valorant, sportsgames, dota2 |
| Thursday morning | stories for all fifteen channels, two weeks ahead, reserves of at least two each, lessons |

**Stand-ins.** Every Monday has a finished story in the queue with `"stand_in": true`. The upload robot holds it back until the run of the
evening before (20:09 UTC). Queue the news on the same day with `python3 pipeline/story.py queue <channel> <id>=<date>`: the stand-in then
moves to the reserve by itself. Push the news before 20:09 UTC on Sunday (politics is first: 7 am US Eastern on Monday). When a new week is
planned, add `"stand_in": true` to its Monday story by hand.

A video must be on main and recorded before the publish run of 20:09 UTC on the day before it goes out; the robot also runs at 12:17 and 15:43 UTC.
News for a channel that is not ready is not made.
