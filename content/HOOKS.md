# Hooks for the sports Shorts

The owner approved the animation and asked for crazier hooks from the second Short on (22 Dec 2026).
Rules adapted from `skills/yt-script/hooks.json` in Jakeschincariol/youtube-agent-skill (MIT) and from what
beats its channel's median on YouTube.

1. The first sentence is the craziest true thing in the story, in 5 to 10 words, and it confirms the title.
   "This man won and lost the same NBA game." Not the setup, not the year, not who he is.
2. The second sentence makes it stranger, never explains it. "He even scored for both teams."
3. Frame one already shows the impossible picture with at most 3 words on it (LOST / WON, TOTAL POINTS 18).
   It must work with the sound off.
4. Something hits (cut, zoom, colour flip, sound) on each key word of the first 3 seconds.
5. The explanation starts after about 5 seconds. Keep one question open until the last scene.
6. The last line flows back into the first ("Four years later, the NBA adds a shot clock. Why?"), and the last
   frame matches frame one.
7. Crazy, never false: every claim in a hook needs a source in the script. No rumours, nothing about private life.

Openings of the first three Shorts:

| Short | First line | Formula |
|---|---|---|
| Wilt | The man who scored 100 points in one NBA game had a secret weapon. | The Insider |
| Money | This man won and lost the same NBA game. | Impossible Claim |
| 19-18 | An NBA team once scored 18 points. In the whole game. | The Statistic |

Openings that worked on paper for the other sports (week of 28 December 2026). Reuse the shape, never the story:

| Shape | Example |
|---|---|
| A nobody decides something huge | A prisoner on a tractor decided an NFL game. / A dishwasher beat England, at the World Cup. |
| The opposite of what should happen | He threw 12 perfect innings. And lost. / This team scored in its own goal. On purpose. To win. |
| A number nobody believes | He scored three goals, in 21 seconds. / This team lost a football game, 222 to nothing. |
| The wrong place | This NHL team played a game inside a prison. / In Detroit, hockey fans throw real octopuses on the ice. |
| Everyday thing, strange cause | Red cards exist, because of a traffic light. / Every major league baseball is rubbed with secret mud. |
| It makes no sense until the end | This baseball player was traded, for himself. |

Do not open two channels with the same shape on the same day, and do not use one shape on a channel twice in a row.

## Voice

The owner wants nothing that can expire, run out or cost money (22 Dec 2026). So no credit-based voices: Adam
(ElevenLabs, through vidIQ) was tried and dropped, and nobody else's voice is ever copied. The narrator is our own voice,
designed from a written description with an open model and kept in `assets/voices/<name>/`. The workflow `record.yml`
reads every new script with it on GitHub's free runners and saves the recording beside the script
(`pipeline/record.py`). `keep-voice.yml` keeps our own copy of the models in the repository's releases. If a recording is
missing or unusable, `pipeline/voice.py` reads the script with Kokoro, so a video is never missed.
