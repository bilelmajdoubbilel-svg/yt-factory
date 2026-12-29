"""Our own music for every video: written by this file, played by the instruments of a free sound font.

    python pipeline/score.py <band> <out.wav> [--id some-video-s1] [--at 0,5.1,11,18,30,41,48] [--long]     # try one

Each channel has a band (BANDS: instruments, grooves, chords, tempo); each video gets its own piece from its id, so no two
videos share a track and nobody else can own it. The piece follows the story: a sting and a held breath under the hook, the
beat drops with the second scene, more players join, everything stops for two beats just before the turn, the whole band
plays the turn, and the last bar hangs on a chord that leads back to the first, for the replay. The parts of a piece get a
whole number of beats between those moments, so the hits land exactly on the cuts.

Needs fluidsynth and FluidR3_GM.sf2 (MIT licence; Ubuntu packages fluidsynth and fluid-soundfont-gm). look_hoops.py takes a
CC0 track of music/shared when they are missing.
"""
import argparse
import os
import random
import shutil
import struct
import subprocess
import tempfile
from pathlib import Path

import numpy as np
import soundfile as sf

LEVEL = -25      # loudness of the piece in dB; with a voice it plays PAUSE dB under the speech, and UNDER dB while somebody speaks
PAUSE, UNDER = 9, 17
STING = -18      # the loudest moment of the stings
FONTS = ("/usr/share/sounds/sf2/FluidR3_GM.sf2", "/usr/share/soundfonts/FluidR3_GM.sf2")
REAL = Path(os.environ.get("BANKS") or Path(__file__).resolve().parent.parent / "models" / "banks")      # recorded instruments (see BANDS "real")
SCALES = {"major": (0, 2, 4, 5, 7, 9, 11), "mixo": (0, 2, 4, 5, 7, 9, 10), "minor": (0, 2, 3, 5, 7, 8, 10), "dorian": (0, 2, 3, 5, 7, 9, 10),
          "harmonic": (0, 2, 3, 5, 7, 8, 10), "phrygian": (0, 1, 3, 5, 7, 8, 10)}
KICK, STICK, SNARE, CLAP, HAT, PEDAL, OPEN, CRASH, RIDE, TAMB, SPLASH, COWBELL, CABASA, SHAKER, CLAVES, BLOCK, LOWBLOCK, TRIANGLE = (
    36, 37, 38, 39, 42, 44, 46, 49, 51, 54, 55, 56, 69, 70, 75, 76, 77, 81)

# One bar is sixteen steps: X loud, x normal, o soft, . nothing. The first pattern of a kind is the light one, the second the full one.
GROOVES = {
    "boombap": {KICK: "X.....x...X.....", SNARE: "....X.......X..o", HAT: "x.o.x.o.x.o.x.oo"},
    "funk": {KICK: "X..x..x...x..x..", SNARE: "....X..o.o..X...", HAT: "x.oox.oox.oox.x.", TAMB: "....x.......x..."},
    "disco": {KICK: "X...X...X...X...", SNARE: "....x.......x...", OPEN: "..x...x...x...x.", CLAP: "....x.......x..."},
    "march": {KICK: "X.......X.......", SNARE: "x..xx.x.x..xx.xx", PEDAL: "....x.......x..."},
    "stomp": {KICK: "X...X.....X.X...", CLAP: "....X.......X...", TAMB: "x.x.x.x.x.x.x.x."},
    "swing": {KICK: "X.......x.......", PEDAL: "....x.......x...", RIDE: "x...x.o.x...x.o.", STICK: "....o.......o..o"},
    "brush": {KICK: "X.......o.......", SNARE: "o...x...o...x.o.", HAT: "..o...o...o...o."},
    "samba": {KICK: "X..xX..xX..xX..x", STICK: "x..x..x...x.x...", SHAKER: "xoxoxoxoxoxoxoxo"},
    "clock": {BLOCK: "x.......x.......", LOWBLOCK: "....x.......x...", SHAKER: "..o...o...o...o.", KICK: "X.........x....."},
    "pulse": {KICK: "X...X...X...X...", HAT: "..x...x...x...x.", STICK: "......x.......x."},
    "trap": {KICK: "X......x..x.....", CLAP: "........X.......", HAT: "x.x.x.xxx.x.xoxo"},
    "half": {KICK: "X.........x.....", SNARE: "........X.......", HAT: "x...o...x...o.o."},
    "epic": {41: "X..x..x.X..x..xx", KICK: "X.......X.......", TAMB: "....o.......o..."},
    "bounce": {KICK: "X..x..X...x.x...", SNARE: "....X.......X...", HAT: "..x...x...x...x.", COWBELL: "x.....o........."},
    "arcade": {KICK: "X...x...X...x...", SNARE: "....X.......X.x.", HAT: "xoxoxoxoxoxoxoxo"},
    "tavern": {KICK: "X.....x.....X...", TAMB: "....x...x.....x.", 60: "x..o..x..o..x.o."},
}
# Bass: 1 root, 3 third, 5 fifth, 8 octave, 7 the note under the octave, - keep holding.
BASS = {"walk": "1---3---5---7---", "pump": "1.1.1.1.1.1.1.5.", "funk": "1..1..8...5.7.8.", "root": "1-------1-----5-", "two": "1-----..5-----..", "octave": "1.8.1.8.1.8.1.8.",
        "sync": "1--1----5--8----", "deep": "1---------------", "march": "1...5...1...5.7."}
# Chords: x short, - keep holding.
COMP = {"off": "..x...x...x...x.", "stab": "x-....x-....x-..", "pads": "x---------------", "charleston": "x-....x-........", "back": "....x-......x-..", "push": "x--x--x---x--x--",
        "eight": "x.x.x.x.x.x.x.x."}
# Broken chords: which note of the chord on each step.
ARP = {"up": "0.1.2.3.2.1.2.1.", "roll": "0121012101210123", "skip": "0..2..1..3..2.1.", "pluck": "0...2...1...3...", "gallop": "0.120.120.120.12", "answer": "........3.2.1.2."}

# program numbers are General MIDI: 0 piano, 3 honky-tonk, 4 electric piano, 6 harpsichord, 7 clavinet, 11 vibraphone, 12 marimba, 13 xylophone ...
BANDS = {
    "arena-funk": dict(bpm=(94, 104), scales=["dorian", "minor"], keys=[38, 40, 43], chords=["1-1-4-1", "1-4-1-5", "1-7-4-1", "1-6-4-5"], grooves=["boombap", "funk"], bass=[33, 36], bassline=["funk", "sync"],
                       comp=[7, 4], comping=["off", "stab", "back"], arp=[28, 11], arps=["skip", "answer"], lead=[61, 56, 65], pad=48, kit=0, swing=.12, tick=HAT),
    "street-samba": dict(bpm=(108, 118), scales=["major", "mixo"], keys=[43, 45, 40], chords=["1-5-6-4", "1-4-5-1", "1-6-4-5", "1-7-4-1"], grooves=["samba", "stomp"], bass=[32], bassline=["two", "sync"],
                         comp=[24, 25], comping=["push", "off"], arp=[12, 45], arps=["roll", "skip"], lead=[73, 21, 22], pad=49, kit=0, swing=0, tick=SHAKER,
                         # surdo and hand drums, shaker, claps, agogo bells and congas, a nylon guitar and a finger bass: all recorded, all CC0 or free
                         real=dict(play={32: ("bass.sf2", 0, 0, 0), 24: ("guitar.sf3", 0, 24, 8), 25: ("guitar.sf3", 0, 24, 8), 45: ("world.sf3", 0, 46, 8.5)}, kit=("world.sf3", 128, 25), level=127,
                                   drums={KICK: 35, STICK: 37, SHAKER: 70, CLAP: 39, TAMB: 71},
                                   extra={67: "X..x....X..x....", 68: "......x.....x.x.", 63: "..x...X...x...X.", 64: "...x.......x...x", 62: "x...x...x...x..."})),
    "marching-band": dict(bpm=(98, 108), scales=["minor", "dorian"], keys=[41, 43, 38], chords=["1-6-7-1", "1-4-1-5", "1-7-6-7", "1-1-6-7"], grooves=["march", "stomp"], bass=[58, 58], bassline=["march", "pump"],
                          comp=[61, 60], comping=["stab", "charleston"], arp=[13, 45], arps=["gallop", "answer"], lead=[56, 60, 61], pad=48, kit=16, swing=0, tick=STICK),
    "ragtime": dict(bpm=(112, 126), scales=["major"], keys=[41, 43, 36], chords=["1-6-2-5", "1-4-1-5", "1-1-2-5", "1-3-4-5"], grooves=["swing", "brush"], bass=[32, 58], bassline=["two", "walk"],
                    comp=[3], comping=["off", "back"], arp=[13, 105], arps=["skip", "pluck"], lead=[71, 59, 64], pad=48, kit=40, swing=.3, tick=PEDAL),
    "rink-organ": dict(bpm=(102, 114), scales=["minor", "harmonic"], keys=[40, 42, 45], chords=["1-6-3-7", "1-4-5-1", "1-7-6-5", "1-1-4-5"], grooves=["pulse", "stomp"], bass=[34, 33], bassline=["pump", "octave"],
                       comp=[17, 18], comping=["stab", "off"], arp=[45, 11], arps=["roll", "up"], lead=[17, 27, 48], pad=48, kit=16, swing=0, tick=STICK),
    "red-carpet": dict(bpm=(112, 120), scales=["dorian", "major"], keys=[45, 41, 43], chords=["1-4-1-4", "1-6-2-5", "4-5-3-6", "1-3-4-5"], grooves=["disco", "funk"], bass=[36, 33], bassline=["octave", "funk"],
                       comp=[4, 28], comping=["off", "eight"], arp=[11, 46], arps=["skip", "roll"], lead=[48, 61, 66], pad=50, kit=0, swing=0, tick=CLAP),
    "newsroom": dict(bpm=(100, 108), scales=["minor", "dorian"], keys=[38, 41, 43], chords=["1-1-6-7", "1-6-4-5", "1-7-6-7", "1-4-6-5"], grooves=["pulse", "clock"], bass=[38, 39], bassline=["pump", "octave"],
                     comp=[45, 48], comping=["eight", "stab"], arp=[12, 11], arps=["roll", "gallop"], lead=[48, 60, 68], pad=89, kit=24, swing=0, tick=BLOCK),
    "cool-jazz": dict(bpm=(96, 108), scales=["dorian", "major"], keys=[41, 43, 38], chords=["2-5-1-6", "1-4-3-6", "1-6-2-5", "1-4-1-5"], grooves=["swing", "boombap"], bass=[32], bassline=["walk", "two"],
                      comp=[4, 0], comping=["charleston", "off"], arp=[11, 26], arps=["answer", "skip"], lead=[66, 59, 11], pad=49, kit=32, swing=.26, tick=RIDE, seventh=True),
    "chess-clock": dict(bpm=(90, 100), scales=["harmonic", "minor"], keys=[38, 40, 36], chords=["1-4-5-1", "1-6-4-5", "1-7-6-5", "1-5-6-4"], grooves=["clock", "half"], bass=[43, 42], bassline=["two", "march"],
                        comp=[6, 45], comping=["off", "charleston"], arp=[45, 6], arps=["up", "roll"], lead=[70, 71, 42], pad=48, kit=48, swing=0, tick=BLOCK),
    "island-bounce": dict(bpm=(118, 128), scales=["major", "mixo"], keys=[43, 41, 45], chords=["1-5-6-4", "1-4-6-5", "4-1-5-6", "1-7-4-1"], grooves=["bounce", "disco"], bass=[38, 36], bassline=["octave", "sync"],
                          comp=[12, 4], comping=["off", "push"], arp=[114, 13], arps=["skip", "roll"], lead=[80, 75, 12], pad=90, kit=25, swing=0, tick=SHAKER),
    "hero-strings": dict(bpm=(96, 106), scales=["minor", "dorian"], keys=[38, 40, 36], chords=["1-6-3-7", "1-6-7-1", "1-4-6-5", "1-3-7-4"], grooves=["epic", "half"], bass=[43, 48], bassline=["pump", "march"],
                         comp=[48, 45], comping=["eight", "stab"], arp=[46, 45], arps=["roll", "gallop"], lead=[60, 40, 68], pad=52, kit=48, swing=0, tick=TRIANGLE),
    "last-round": dict(bpm=(84, 94), scales=["phrygian", "minor"], keys=[36, 38, 41], chords=["1-1-2-1", "1-6-1-7", "1-2-1-7", "1-1-6-5"], grooves=["half", "trap"], bass=[39, 38], bassline=["deep", "sync"],
                       comp=[89, 4], comping=["pads", "charleston"], arp=[11, 98], arps=["pluck", "answer"], lead=[81, 42, 87], pad=95, kit=25, swing=0, tick=STICK),
    "neon-trap": dict(bpm=(134, 146), scales=["minor", "harmonic"], keys=[40, 42, 38], chords=["1-6-3-7", "1-4-6-5", "1-1-6-7", "1-7-4-6"], grooves=["trap", "half"], bass=[38, 39], bassline=["sync", "deep"],
                      comp=[4, 90], comping=["pads", "back"], arp=[108, 11], arps=["skip", "gallop"], lead=[81, 80, 73], pad=88, kit=25, swing=0, tick=HAT),
    "chip-tune": dict(bpm=(128, 140), scales=["major", "mixo"], keys=[43, 45, 41], chords=["1-5-6-4", "1-4-5-1", "4-5-3-6", "1-6-4-5"], grooves=["arcade", "pulse"], bass=[38, 80], bassline=["octave", "pump"],
                      comp=[81, 80], comping=["off", "eight"], arp=[80, 13], arps=["roll", "up"], lead=[80, 82, 79], pad=90, kit=24, swing=0, tick=HAT),
    "old-tavern": dict(bpm=(92, 102), scales=["dorian", "mixo", "minor"], keys=[38, 40, 43], chords=["1-7-4-1", "1-4-7-1", "1-7-6-7", "1-3-7-4"], grooves=["tavern", "stomp"], bass=[43, 70], bassline=["two", "march"],
                       comp=[24, 105], comping=["push", "off"], arp=[15, 46], arps=["gallop", "up"], lead=[73, 22, 110], pad=52, kit=48, swing=0, tick=TAMB),
}
VOL = {"X": 1.0, "x": .78, "o": .5}

# Recorded instruments that take the place of a General MIDI one: program -> (file in models/banks, bank, program, dB louder, so that it is as loud as
# the one before: measured with the same notes). All CC0 or free for any use, credits in models/BANKS.md. Slow bowed and blown recordings are left out:
# in quick tunes they come too late. A band may have its own ("real": {"play": ...}) and a recorded drum kit ("real": {"kit": ...}).
RECORDED = {32: ("iowa_strings.sf3", 2, 43, 4), 33: ("bass.sf2", 0, 0, 0), 0: ("piano_osiris.sf3", 0, 0, 8), 24: ("guitar.sf3", 0, 24, 6), 45: ("iowa_strings.sf3", 2, 41, 8),
            46: ("world.sf3", 0, 46, 0), 114: ("steel_drum.sf3", 0, 114, 6)}
ROCK = dict(kit=("rusty.sf3", 0, 0), level=127, drums={d: d for d in (KICK, STICK, SNARE, HAT, PEDAL, OPEN, RIDE, CRASH, 41, 43, 45, 47, 48, 50)})      # a big old drum kit
for _band in ("arena-funk", "marching-band", "rink-organ", "red-carpet"):
    BANDS[_band]["real"] = ROCK


def files(band):
    """The files of models/banks a band can use (pipeline/banks.py fetches them)."""
    own = band.get("real") or {}
    play = {**RECORDED, **own.get("play", {})}
    return {play[p][0] for part in ("bass", "comp", "arp", "lead") for p in band[part] if p in play} | ({own["kit"][0]} if own.get("kit") else set())


class Tape:
    """MIDI events in seconds; one tick of the file is one millisecond."""

    def __init__(self):
        self.ev = []

    def msg(self, t, *b):
        self.ev.append((max(0, round(t * 1000)), 1 if b[0] >> 4 != 8 else 0, bytes(b)))

    def note(self, ch, t, length, pitch, vel):
        pitch, vel = int(min(120, max(12, pitch))), int(min(127, max(1, vel)))
        self.msg(t, 0x90 | ch, pitch, vel)
        self.msg(t + max(.03, length), 0x80 | ch, pitch, 0)

    def setup(self, ch, program, volume, pan, room, bank=None):
        for control, value in ((7, volume), (10, pan), (91, room), (93, 10)):
            self.msg(0, 0xB0 | ch, control, value)
        self.msg(0, 0xC0 | ch, program)

    def choose(self, ch, bank, program):
        for control, value in ((0, bank >> 7), (32, bank & 127)):
            self.msg(0, 0xB0 | ch, control, value)
        self.msg(0, 0xC0 | ch, program)

    def save(self, path):
        out, last = bytearray(b"\x00\xff\x51\x03" + (500000).to_bytes(3, "big")), 0
        for t, _, b in sorted(self.ev, key=lambda e: e[:2]):
            n, part = t - last, []
            while True:
                part.append(n & 127 | (128 if part else 0))
                n >>= 7
                if not n:
                    break
            out += bytes(reversed(part)) + b
            last = t
        out += b"\x00\xff\x2f\x00"
        Path(path).write_bytes(b"MThd" + struct.pack(">IHHH", 6, 0, 1, 500) + b"MTrk" + struct.pack(">I", len(out)) + bytes(out))


class Piece:
    def __init__(self, band, seed):
        b, r = BANDS[band], random.Random(seed)
        self.b, self.r, self.tape = b, r, Tape()
        mode = r.choice(b["scales"])
        self.scale, self.key, self.lift, self.sharp = SCALES[mode], r.choice(b["keys"]), False, mode == "harmonic"
        self.bpm = r.uniform(*b["bpm"])
        self.roads = r.sample(b["chords"], 2)               # one row of chords for the story, one for the turn
        self.light, self.full = r.sample(b["grooves"], 2) if r.random() < .5 else b["grooves"]
        self.bassline = r.sample(b["bassline"], 2)
        self.comping, self.arp = r.choice(b["comping"]), r.sample(b["arps"], 2)
        self.tune = self.motif()
        self.sound = {"bass": r.choice(b["bass"]), "comp": r.choice(b["comp"]), "arp": r.choice(b["arp"]), "lead": r.choice(b["lead"])}
        t = self.tape
        t.setup(0, self.sound["bass"], 104, 64, 15)
        t.setup(1, self.sound["comp"], 78, 46, 45)
        t.setup(2, self.sound["arp"], 76, 84, 55)
        t.setup(3, self.sound["lead"], 80, 60, 60)
        t.setup(4, b["pad"], 62, 64, 70)
        t.setup(5, 47, 100, 64, 60)                          # timpani for the hits
        t.setup(9, b["kit"], 96, 64, 25)
        # recorded instruments: each file of its own gets a row of banks of its own (256, 512 ...), so nothing hides anything else
        self.real, own = [], b.get("real") or {}

        def bank(file):
            if file not in self.real:
                self.real.append(file)
            return 256 * (self.real.index(file) + 1)
        play = {**RECORDED, **own.get("play", {})}
        for ch, (program, volume) in enumerate(((self.sound["bass"], 104), (self.sound["comp"], 78), (self.sound["arp"], 76), (self.sound["lead"], 80), (b["pad"], 62))):
            file, row, new, louder = play.get(program, ("", 0, 0, 0))
            if file and (REAL / file).exists():
                t.choose(ch, bank(file) + row, new)
                t.msg(0, 0xB0 | ch, 7, min(127, round(volume * 10 ** (louder / 40))))
        self.skins, self.extra = {}, {}                      # drum of a groove -> the recorded one, on a channel of its own
        if own.get("kit") and (REAL / own["kit"][0]).exists():
            file, row, kit = own["kit"]
            self.skins, self.extra = own["drums"], own.get("extra", {})
            t.setup(10, kit, own.get("level", 110), 70 if self.extra else 64, 30)
            t.choose(10, bank(file) + row, kit)
        self.last, self.heard = None, []                     # heard: which chord sounds when, for the stings

    def motif(self):
        """A tune of two bars, as steps of the scale above the root of the chord: strong beats sit on notes of the chord."""
        r, out = self.r, []
        for bar in range(2):
            rhythm = r.choice([(0, 6, 12), (0, 3, 6, 12), (0, 4, 6, 8), (2, 4, 6, 12), (0, 6, 8, 14), (4, 6, 8, 12)])
            at = r.choice([0, 2, 4])
            for k, step in enumerate(rhythm):
                end = rhythm[k + 1] if k + 1 < len(rhythm) else 16
                if step % 8 == 0:
                    at = min((0, 2, 4, 7), key=lambda c: (abs(c - at), r.random()))
                out.append((bar, step, min(5, end - step), at))
                at = max(-1, min(8, at + r.choice([-2, -1, 1, 2])))
        return out

    def pitch(self, degree, octave=0):
        lift = self.lift and degree % 7 == 6 and self.scale[6] == 10      # the leading note of a fifth in minor
        return self.key + 12 * (octave + degree // 7) + self.scale[degree % 7] + lift

    def chord(self, degree):
        """The notes of a chord near the last one, so that the hand hardly moves."""
        tones = [self.pitch(degree + k) % 12 for k in ((0, 2, 4, 6) if self.b.get("seventh") else (0, 2, 4))]
        best = None
        for low in range(53, 66):
            if low % 12 in tones:
                notes, n = [low], low
                while len(notes) < len(tones):
                    n += 1
                    if n % 12 in tones and n % 12 not in {x % 12 for x in notes}:
                        notes.append(n)
                cost = abs(sum(notes) / len(notes) - (self.last or 62))
                if best is None or cost < best[0]:
                    best = (cost, notes)
        self.last = sum(best[1]) / len(best[1])
        return best[1]

    def play(self, t0, t1, level, road, first=False, gap=0, end=False, bright=0):
        """One part of the story. level 0 hook, 1 light, 2 fuller, 3 the whole band. gap: beats of silence at its end."""
        r, b, tape = self.r, self.b, self.tape
        beats = max(2, round((t1 - t0) * self.bpm / 60))
        beat = (t1 - t0) / beats
        step = beat / 4
        steps, quiet = beats * 4, (beats - gap) * 4
        degrees = [int(x) - 1 for x in road.split("-")]
        bars = (beats + 3) // 4

        def when(k):
            late = b["swing"] * step * 2 if k % 4 == 2 else 0
            return t0 + k * step + late + r.uniform(-.004, .006)
        if not first:
            self.hit(t0, degrees[0], 1.0 if level == 3 else .75)
        for bar in range(bars):
            degree, at = degrees[bar % len(degrees)], bar * 16
            if end and bar == bars - 1:
                degree = 4                                    # hangs on the fifth, so the first note of the replay answers it
            n = min(16, quiet - at)
            if n <= 0:
                break
            self.lift = degree == 4 and (self.sharp or (end and bar == bars - 1))
            self.heard.append((t0 + at * step, degree, self.lift))
            notes, grow = self.chord(degree), bar / max(1, bars - 1)
            root = self.pitch(degree)
            root -= 12 if root > self.key + 9 else 0
            if level == 0:
                self.breath(when, at, n, root, notes, step, grow)
                continue
            line = BASS[self.bassline[level > 2]]
            for k in range(n):
                if line[k] in "13578":
                    length = 1
                    while k + length < n and line[k + length] == "-":
                        length += 1
                    up = {"1": 0, "3": self.pitch(degree + 2) - self.pitch(degree), "5": 7 if (self.pitch(degree + 4) - self.pitch(degree)) == 7 else 6, "8": 12, "7": 10}[line[k]]
                    tape.note(0, when(at + k), length * step * .92, root + up, 92 - (0 if k % 8 == 0 else 12) + r.randint(-4, 4))
                if COMP[self.comping][k] == "x":
                    length = 1
                    while k + length < n and COMP[self.comping][k + length] == "-":
                        length += 1
                    for p in notes:
                        tape.note(1, when(at + k), length * step * .85, p, 62 + 6 * level + r.randint(-6, 6))
                figure = ARP[self.arp[level > 2]][k]
                if level >= 2 and figure != ".":
                    i = int(figure)
                    tape.note(2, when(at + k), step * 1.6, notes[i % len(notes)] + 12 * (1 + i // len(notes)), 60 + 5 * level + r.randint(-7, 7))
            groove = GROOVES[self.full if level > 2 else self.light]
            for drum, row in groove.items():
                if level == 1 and drum in (SNARE, CLAP, OPEN, CRASH) and bar < bars // 2:
                    continue                                  # the backbeat comes in half way
                for k in range(n):
                    if row[k] != ".":
                        ch, key = (10, self.skins[drum]) if drum in self.skins else (9, drum)
                        tape.note(ch, when(at + k), .1, key, (96 if ch == 9 else 118) * VOL[row[k]] * (.8 + .07 * level) + r.randint(-6, 5))
            for drum, row in (self.extra.items() if level > 1 else ()):
                for k in range(n):
                    if row[k] != ".":
                        tape.note(10, when(at + k), .1, drum, 112 * VOL[row[k]] * (.78 + .07 * level) + r.randint(-8, 6))
            if level == 3 or (level == 2 and bar % 4 >= 2):
                for part, k, length, up in self.tune:
                    if part == bar % 2 and k < n:
                        up += r.choice([0, 0, 0, 2, -2]) if bar % 4 == 3 and k > 8 else 0
                        tape.note(3, when(at + k), length * step * .9, self.pitch(degree + up, 2 + bright), 66 + 8 * (level - 2) + (6 if k % 8 == 0 else 0) + r.randint(-5, 5))
            if level == 3:
                for p in notes:
                    tape.note(4, t0 + at * step, n * step * .98, p, 58)
            if bar % 4 == 3 and level >= 2 and n == 16 and not gap:
                for k, drum in ((12, 50), (13, 50), (14, 47), (15, 45)):
                    tape.note(9, when(at + k), .1, drum, 80 + 4 * (k - 12))
        self.lift = False
        if gap:
            self.hit(t0 + quiet * step, degrees[((quiet - 1) // 16) % len(degrees)], .6, short=True)

    def breath(self, when, at, n, root, notes, step, grow):
        """Under the hook: a low held note, a tick, a chord that swells, and a roll into the first cut."""
        t = self.tape
        t.note(0, when(at), n * step * .97, root, 84)
        for p in notes[:3]:
            t.note(4, when(at), n * step, p, 44 + 26 * grow)
        for k in range(0, n, 2):
            t.note(*((10, when(at + k), .08, self.skins[self.b["tick"]]) if self.b["tick"] in self.skins else (9, when(at + k), .08, self.b["tick"])), (74 if k % 4 == 0 else 50) + 14 * grow)
        for k in range(0, n, 4):
            t.note(2, when(at + k + 2), step * 1.4, notes[(k // 4) % len(notes)] + 12, 52 + 14 * grow)
        if grow == 1:
            for k in range(max(0, n - 8), n):
                x = (k - (n - 8)) / 8
                t.note(9, when(at + k), .06, SNARE, 26 + 62 * x)
                t.note(5, when(at + k), step, self.key, 30 + 60 * x)

    def hit(self, t, degree, power, short=False):
        root = self.pitch(degree)
        root -= 12 if root > self.key + 9 else 0
        n = self.tape
        n.note(5, t, .9, root, 108 * power)
        n.note(9, t, .2, KICK, 110 * power)
        if not short:
            n.note(9, t, 1.5, CRASH, 92 * power)
        for p in self.chord(degree):
            n.note(1, t, .16 if short else .32, p, 100 * power)


# Little musical answers to the picture, always in the chord of that moment: they stand in for the recorded stingers, which know no key.
STINGS = {"cc0:success-1": "good", "cc0:success-2": "good", "cc0:success-3": "good", "cc0:success-4": "good", "cc0:success-bell": "bell", "cc0:success-chime": "bell", "cc0:bell-ding": None,
          "cc0:stinger-win-brass": "win", "cc0:stinger-win-piano": "win", "cc0:stinger-win-strings": "win", "cc0:stinger-win-vibraphone": "win", "cc0:stinger-fanfare-short": "win",
          "cc0:stinger-serious-low": "dark", "cc0:stinger-pizzicato-short": "pluck", "cc0:stinger-sax-short": "lick", "cc0:stinger-steel-drums-short": "lick",
          "cc0:stinger-hit-short": "hit", "cc0:stinger-energetic-hit": "hit", "cc0:stinger-calm-pad": "pad", "cc0:swell-soft-3s": "pad"}


def stings(piece, events, total, out):
    """events: (second, name of the cue, volume). Writes one track of `total` seconds that is mixed like an effect."""
    r, t = piece.r, Tape()
    for ch, program in enumerate((61, 9, 14, 43, 45, piece.sound["lead"], 55, 49)):
        t.setup(ch, program, 104, 64, 60)
    t.setup(8, 47, 110, 64, 60)
    for at, name, vol in events:
        _, degree, piece.lift = max((c for c in piece.heard if c[0] <= at + .05), default=piece.heard[0], key=lambda c: c[0])
        kind, v = STINGS[name], 58 + 110 * min(.6, vol)
        root = piece.pitch(degree, 2)
        root -= 12 if root > 74 else 0
        tones = [root + piece.pitch(degree + k) - piece.pitch(degree) for k in (0, 2, 4, 7, 9)]
        if kind == "win":
            for k, p in enumerate(tones[:4]):
                t.note(0, at + .09 * k, .1 if k < 3 else .75, p, v + 3 * k)
            for p in tones[1:3]:
                t.note(0, at + .27, .75, p, v - 8)
            t.note(8, at + .27, .6, root - 24, v)
        elif kind == "good":
            a, b = r.choice([(2, 3), (0, 2), (1, 3)])
            t.note(1, at, .12, tones[a] + 12, v)
            t.note(1, at + .1, .5, tones[b] + 12, v + 8)
        elif kind == "bell":
            for k, p in enumerate((tones[0], tones[2], tones[3])):
                t.note(1, at + .05 * k, .9, p + 12, v)
            t.note(2, at + .1, 1.2, tones[3], v - 14)
        elif kind == "dark":
            for p in (root - 24, root - 12, tones[1] - 12):
                t.note(3, at, 1.1, p, v + 10)
            t.note(8, at, 1, root - 24, v + 14)
        elif kind == "pluck":
            for k, i in enumerate(r.choice([(2, 1, 0), (0, 2, 1), (3, 2, 0), (0, 1, 3)])):
                t.note(4, at + .13 * k, .2, tones[i], v + 6)
        elif kind == "lick":
            for k, i in enumerate(r.choice([(2, 1, 3), (0, 1, 2), (3, 4, 2)])):
                t.note(5, at + .12 * k, .14 if k < 2 else .5, tones[i], v)
        elif kind == "hit":
            for p in tones[:3]:
                t.note(6, at, .35, p - 12, v + 6)
            t.note(8, at, .7, root - 24, v + 10)
        elif kind == "pad":
            for p in tones[:4]:
                t.note(7, at, 2.2, p - 12, v - 10)
    with tempfile.TemporaryDirectory() as tmp:
        t.save(f"{tmp}/stings.mid")
        x, rate = perform(f"{tmp}/stings.mid", tmp)
    x = np.pad(x, ((0, max(0, int(total * rate) - len(x))), (0, 0)))[:int(total * rate)]
    k = int(.05 * rate)
    loudest = max(float(np.sqrt(np.mean(x[i:i + k] ** 2))) for i in range(0, len(x) - k, k))
    sf.write(str(out), np.clip(x * 10 ** (STING / 20) / max(1e-6, loudest), -.98, .98), rate)


def perform(midi, tmp, real=()):
    Path(f"{tmp}/fonts.cfg").write_text("".join(f'load "{REAL / f}" 1 {256 * (i + 1)}\n' for i, f in enumerate(real)))
    subprocess.run(["fluidsynth", "-ni", "-q", "-g", "0.7", "-r", "44100", "-o", "synth.midi-bank-select=mma", "-f", f"{tmp}/fonts.cfg", "-F", f"{tmp}/raw.wav", font(), midi], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    return sf.read(f"{tmp}/raw.wav", always_2d=True)


def plan(starts, total, long=False, turn=None):
    """The parts of the piece: (start, end, level, which row of chords, options)."""
    n = len(starts)
    if long:                                                  # starts are the chapters
        levels, edges = [1, 2, 1, 3, 1, 2, 3, 2, 3], list(starts) + [total]
        out = []
        for k in range(n):
            a, z = edges[k], edges[k + 1]
            mid = a + (z - a) * .55
            out.append((a, mid, 0 if k == 0 else 1, k % 2, dict(first=k == 0)))
            out.append((mid, z, levels[k % len(levels)], (k + 1) % 2, dict(gap=2 if k + 1 < n else 0, end=k + 1 == n, bright=0)))
        return out
    if n < 4:
        return [(0, starts[1] if n > 1 else total / 3, 0, 0, dict(first=True)), (starts[1] if n > 1 else total / 3, total, 2, 0, dict(end=True))]
    turn = turn if turn and 2 <= turn < n - 1 else max(2, min(n - 2, round(.68 * (n - 1))))
    build = max(2, (1 + turn) // 2 + (turn > 3))
    parts = [(0, starts[1], 0, 0, dict(first=True))]
    if build < turn:
        parts += [(starts[1], starts[build], 1, 0, {}), (starts[build], starts[turn], 2, 0, dict(gap=2))]
    else:
        parts += [(starts[1], starts[turn], 2, 0, dict(gap=2))]
    return parts + [(starts[turn], starts[n - 1], 3, 1, {}), (starts[n - 1], total, 2, 0, dict(end=True))]


def font():
    return next((f for f in FONTS if Path(f).exists()), None)


def ready():
    return bool(shutil.which("fluidsynth") and font())


def step_back(n, rate, voice):
    """How loud the music may be at every moment: PAUSE dB under the speech, UNDER dB while somebody speaks."""
    v, r = sf.read(str(voice), always_2d=True)
    hop = r // 50
    v = v.mean(axis=1)[:len(v) // hop * hop].reshape(-1, hop)
    loud = np.sqrt(np.mean(v ** 2, axis=1))
    talks = loud > .12 * np.percentile(loud, 95)
    speech, gain, g = float(np.sqrt(np.mean(loud[talks] ** 2))), np.empty(len(loud)), 1.0
    low = 10 ** ((PAUSE - UNDER) / 20)
    for i, on in enumerate(talks):                           # down in 0.05 s, up again in 0.3 s
        g += ((low if on else 1.0) - g) * (.35 if on else .065)
        gain[i] = g
    at = np.arange(n) / rate
    return (np.interp(at, np.arange(len(gain)) / 50, gain) * speech * 10 ** ((-PAUSE - LEVEL) / 20))[:, None]


def write(band, name, starts, total, out, long=False, turn=None, voice=None):
    """Write the piece for one video as a wav of `total` seconds; with a voice file it steps back while somebody speaks.
    Returns the piece."""
    piece = Piece(band, name)
    piece.hit(0, 0, .9)                                       # the first thing heard
    for a, z, level, road, how in plan(starts, total, long, turn):
        piece.play(a, z, level, piece.roads[road], **how)
    with tempfile.TemporaryDirectory() as tmp:
        piece.tape.save(f"{tmp}/piece.mid")
        perform(f"{tmp}/piece.mid", tmp, piece.real)
        # room for the voice: less between 1 and 4 kHz, nothing under 35 Hz
        shape = (f"highpass=f=35,equalizer=f=2200:t=q:w=0.8:g=-4,acompressor=threshold=0.12:ratio=2.5:attack=15:release=180,apad,atrim=0:{total:.3f},"
                 f"afade=t=out:st={total - .12:.3f}:d=0.12")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{tmp}/raw.wav", "-af", shape, "-ar", "44100", "-ac", "2", f"{tmp}/shaped.wav"], check=True)
        x, rate = sf.read(f"{tmp}/shaped.wav")
        middle = x.mean(axis=1, keepdims=True)                 # phones play one channel: some instruments vanish there when they are too wide
        x = middle + .45 * (x - middle)
        x *= 10 ** (LEVEL / 20) / max(1e-6, float(np.sqrt(np.mean(middle ** 2))))
    if voice:
        x *= step_back(len(x), rate, voice)
    sf.write(str(out), np.clip(x, -.98, .98), rate)
    piece.about = f"{band}, {piece.bpm:.0f} bpm, {piece.light}/{piece.full}, chords {piece.roads[0]} and {piece.roads[1]}"
    return piece


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("band", choices=sorted(BANDS))
    a.add_argument("out")
    a.add_argument("--id", default="try-1")
    a.add_argument("--at", default="0,5.1,11.2,18.4,25.9,33.3,41.7,48")
    a.add_argument("--long", action="store_true")
    a = a.parse_args()
    *cuts, end_ = [float(x) for x in a.at.split(",")]
    print(write(a.band, a.id, cuts, end_, a.out, a.long).about)
