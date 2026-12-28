# SentimentChord v25.1 — Semantic Explorer & Quad-App Psych Session

![SentimentChord v25.1 workstation: lyrics on the left, cadence architect and studio engine on the right](screenshot.png)

**Live demo:** https://agenticocho.github.io/sentiment-chord/

> **In one sentence:** you type a line of text — a lyric, a poem, even a sentence from a story — and
> SentimentChord reads how the words *feel*, then builds chords that match that feeling, plays them
> back, and writes your words right over the chords as a lead sheet you can take to a rehearsal.

You do not need to read music, play an instrument, or know any theory to use it. Every musical term
below is explained in plain English the first time it appears, and the app itself does the heavy
lifting: it analyses, suggests, plays, and even checks its own maths.

---

## Table of contents

- [Quick start (60 seconds)](#quick-start-60-seconds)
- [The big idea, in plain English](#the-big-idea-in-plain-english)
- [How to read the screen — a tour of every module](#how-to-read-the-screen--a-tour-of-every-module)
  - [1. The input card — your words go here](#1-the-input-card--your-words-go-here)
  - [2. Sentiment analysis — how the app measures feeling](#2-sentiment-analysis--how-the-app-measures-feeling)
  - [3. Word-to-chord chips — every important word gets a chord](#3-word-to-chord-chips--every-important-word-gets-a-chord)
  - [4. Harmonic Affect Sculptor — nudging the mood by hand](#4-harmonic-affect-sculptor--nudging-the-mood-by-hand)
  - [5. One-tap semantic word seeds — instant mood shortcuts](#5-one-tap-semantic-word-seeds--instant-mood-shortcuts)
  - [6. 428-Progression Semantic Explorer — a library of chord journeys](#6-428-progression-semantic-explorer--a-library-of-chord-journeys)
  - [7. Emotional Cadence Architect & Lead Sheet — seeing the music](#7-emotional-cadence-architect--lead-sheet--seeing-the-music)
  - [8. The four chord slot cards — your progression, up close](#8-the-four-chord-slot-cards--your-progression-up-close)
  - [9. 19-Instrument Studio Engine — choosing how it sounds](#9-19-instrument-studio-engine--choosing-how-it-sounds)
  - [10. Orchestral Bass Layer — the floor under the music](#10-orchestral-bass-layer--the-floor-under-the-music)
  - [11. Bidirectional MIDI & Reverse Affect — keyboards in, feelings out](#11-bidirectional-midi--reverse-affect--keyboards-in-feelings-out)
  - [12. Optional 3-View Synesthetic Observatory — the feeling, as a picture](#12-optional-3-view-synesthetic-observatory--the-feeling-as-a-picture)
  - [13. Top-bar controls — Mirror, Drone, tuning, fullscreen](#13-top-bar-controls--mirror-drone-tuning-fullscreen)
  - [14. Verification Suite — the app tests itself](#14-verification-suite--the-app-tests-itself)
  - [15. Song Arrangement — a 4-section structure](#15-song-arrangement--a-4-section-structure)
  - [16. Quad-App Live Bridge & Session](#16-quad-app-live-bridge--session)
  - [17. Psych Session / Tri-App Psych Bridge](#17-psych-session--tri-app-psych-bridge)
- [A worked example, start to finish](#a-worked-example-start-to-finish)
- [Music words, translated](#music-words-translated)
- [Running it locally](#running-it-locally)
- [Notes & requirements](#notes--requirements)
- [Licence](#licence)

---

## Quick start (60 seconds)

1. Open the [live demo](https://agenticocho.github.io/sentiment-chord/) (or run it locally — see
   [Running it locally](#running-it-locally)).
2. In the text box at top-left, type or paste a line. The default text is a good first try:
   *"The autumn rain falls quietly across the empty street, a lonely shadow of a fading memory."*
3. Click the big cyan **Analyse & Construct Chords** button.
4. Click the green **Play** button and listen. That's it — you now have chords that match your words.
5. Want to keep going? Pick a different journey in the **428-Progression Semantic Explorer**, tweak
   the mood with the sliders, change the instrument, and press Play again.

Everything below explains what each part of the screen does, in the order you meet it.

---

## The big idea, in plain English

Songwriters have always done this by ear: a sad line wants slower, softer, darker chords; an excited
line wants faster, brighter, bigger ones. SentimentChord automates that *first draft* and then hands
you the controls to bend it.

The app works in four steps:

1. **Read the feeling.** It scores your text on three feelings-scale dials (bright↔sad, calm↔intense,
   weak↔powerful) — no music knowledge needed.
2. **Pick chords that fit.** It matches those scores against a library of 428 known chord progressions
   (the patterns behind countless songs) and ranks them by how well they fit.
3. **Show you the result.** Your words are laid over the chords like a real lead sheet, and two graphs
   show you how bright and how tense the music is bar by bar.
4. **Play it back.** Nineteen instruments, a bass layer, and tempo/tuning controls turn the result
   into sound — and you can export it as audio or MIDI.

It is a first-draft machine, not an autopilot: every suggestion can be locked, swapped, nudged, or
replaced by hand.

---

## How to read the screen — a tour of every module

The screenshot at the top is the whole workstation. There are two columns: **your words and feelings
on the left**, **the chords and sound on the right**. Here is every module, top to bottom.

### 1. The input card — your words go here

Top-left card. This is where you start.

- **Mode tabs — Single / Phrase → 4 Chords / Narrative Arc.** *How much music should the app make
  from your text?* **Single** makes one chord idea from one line. **Phrase → 4 Chords** is the
  workhorse: it spreads one phrase across four chords so you can hear a little journey. **Narrative
  Arc** takes several sentences and builds a longer story-shaped piece (you choose how many beats —
  musical moments — each sentence gets, from 8, 16, or 24).
- **Live Score checkbox.** When on, every keystroke re-analyses instantly — the chords chase your
  typing. Turn it off if you want to type in peace and analyse once, on demand.
- **Preset pills — Autumn Rain, Summit Triumph, Dawn Blend, 4-Phrase Lyric, 4-Act Storm Arc.**
  One-click example texts, from a single melancholy line to a four-act mini-drama. Great for seeing
  what the app does before writing your own.
- **The text box.** Type or paste anything: a chorus line, a haiku, a diary entry. Everything
  downstream — feelings, chords, graphs, playback — comes from this box.
- **Analyse & Construct Chords.** The main button. Reads the feeling in your text and builds the
  chord progression.
- **Play / Stop** (and **Play Arc / Stop** in Narrative Arc mode). Plays the progression with the
  sound settings from the Studio Engine (Module 9). Note: browsers only allow sound after a real
  click, so you must press Play yourself — the app can't start audio on its own.

### 2. Sentiment analysis — how the app measures feeling

Directly under the input card. After you analyse, this panel answers: *"What does my text feel like?"*

It uses a well-known psychology model called **Russell's VAD framework**. Instead of a single
happy↔sad slider, every text gets three scores, each from 0 to 1:

| Dial | Plain-English meaning | Low end sounds like | High end sounds like |
|---|---|---|---|
| **Valence (V)** — in the app: *Brightness* | How positive or negative? | Sad, dark, heavy | Happy, bright, hopeful |
| **Arousal (A)** — in the app: *Tension* | How much energy? | Calm, quiet, sleepy | Exciting, urgent, intense |
| **Dominance (D)** — in the app: *Weight* | How much power/control? | Fragile, overwhelmed | Commanding, confident |

The panel shows the three scores as coloured bars, a plain-English label for the overall blend
(e.g. **“Sad + Neutral — 58/42 Blend”**, meaning the text reads mostly sad with a neutral undercurrent),
and uses those numbers to steer everything else:

- **Low valence** → darker minor chords (the sad-sounding kind).
- **Low arousal** → slower tempo (the sample line settles around 72 BPM — a gentle walking pace).
- **Low dominance** → grounded, low bass notes rather than anything pushy.

*Try it:* analyse “I won the championship, we are unstoppable!” and watch all three bars jump.
Then analyse something sleepy like “soft moonlight on quiet water” and watch them fall.

### 3. Word-to-chord chips — every important word gets a chord

Below the feeling bars: **WORD-TO-CHORD CHIPS (AUDITION · +PIN TO SLOT)**.

The app picks out the emotionally loaded words in your text and pairs each with a single chord that
captures that word. For the sample line you get:

| Word | Chord it suggests |
|---|---|
| rain | Asus2 |
| empty | Dm7 |
| lonely | Dm7 |
| shadow | Dm7 |
| memory | Asus2 |

(A “chord” is just a handful of notes played together; names like Asus2 or Dm7 are shorthand for
which notes — you never need to decode them to use the app.)

- **Click a chip** to hear just that word's chord.
- **Click +Pin** to drop that chord straight into your progression (Module 8), replacing the slot
  you have selected. This is the fastest way to write with your own words: find the word that matters
  most, pin its chord, and build around it.

### 4. Harmonic Affect Sculptor — nudging the mood by hand

Three sliders labelled **Brightness (V)**, **Tension (A)**, and **Weight (D)**, each starting at
**+0.00** (meaning “no change”). They are the same three feeling-dials from Module 2, but now *you*
turn them:

- Slide **Brightness up** → chords get happier/brighter, even if your words are sad.
- Slide **Tension up** → more energy and edge.
- Slide **Weight up** → heavier, more commanding, bass-forward feel.

**Reset Bias** returns all three to zero and the app's own reading of your text. Think of it as a
seasoning knob: the text is the recipe, these sliders are salt and spice.

### 5. One-tap semantic word seeds — instant mood shortcuts

A row of single-word buttons — **radiant, melancholy, ethereal, fury, tenderness, dread, hopeful,
cosmic, quiet, triumph** — grouped loosely as bright (radiant, hopeful, triumph), soft (melancholy,
ethereal, quiet, tenderness), and dark/intense (fury, dread, cosmic).

Clicking one *appends that word to your text* and re-analyses, nudging the feeling scores without you
rewriting your lyric. It is the quickest way to answer “what if this felt more dreamy / more furious?”
The **+ Append** toggle chooses whether seeds add to your text or replace it.

### 6. 428-Progression Semantic Explorer — a library of chord journeys

Bottom-left card. A **progression** is a short sequence of chords — the backbone of a song section.
The app ships with **428 of them** (up from 135 in v9), each named and rated by how well it matches
your text's feelings (the percentage at the right). The explorer is backed by a **Semantic Explorer
Studio** — synonym expansion plus a GEMS-9 keyword layer — so it can match a mood even when your
words use different phrasing.

- **Search box**: type a mood or style (“jazz”, “dark”, “lydian”) to filter the library.
- **Mood filter**: lock the library to one family — Joy, Sadness, Anger, Fear, Romance, Hope, Awe,
  Neutral — instead of letting it auto-pick from your text.
- The sample line's top matches include **Jazz joy** (I–ii–V–I), **Canon joy** (the famous
  “Pachelbel” pattern), **Optimistic** (I–iii–vi–IV), and **Circle of fifths** — all scoring 99% for
  that dark little sentence, because the explorer ranks by overall feel, not just sadness.

Those `I – ii – V – I` strings are **Roman numerals**, the universal shorthand musicians use so a
progression can be described in *any* key: uppercase = major (bright) chord, lowercase = minor
(dark) chord, and the number = which step of the scale it sits on. You can ignore them entirely —
click a row and the app plays you that journey in your chosen key.

### 7. Emotional Cadence Architect & Lead Sheet — seeing the music

Top-right card. This is the app's “drawing” of your progression. Two things live here.

**The graphs.** Two lines track your four chords from left to right:

- **Brightness Contour (gold line)** — how bright/happy each chord is. It rises and falls like a
  hillside. In the screenshot it stays low for the first two chords, then climbs — the music
  literally brightens as the sentence goes on.
- **Harmonic Tension (red dotted line)** — how much “pull” or unease the chords create. Flat and low
  means calm and settled; spikes mean drama.

Numbers above the line (15 st, 16 st, 21 st…) measure pitch height in **semitones** — the smallest
steps on a piano between white and black keys. You don't need them; they are there for the curious.

Click any dot on the graph to hear that one chord.

**Cadence Shape presets** — **Story Arc, Heartbreak, Triumph, Suspense, Dreamscape**. One click
reshapes the brightness curve to that emotional outline: Story Arc builds to a peak then resolves;
Heartbreak drops off a cliff; Triumph climbs steadily; Suspense stays tense; Dreamscape floats.
Handy when you know the *shape* of feeling you want but not the chords.

**The scoreboard chips** at the top-right summarise quality: **Voice-Leading: 52 st / 6 st** (how far
the notes have to jump between chords — smaller jumps = smoother, more “natural” movement) and
**|F5| 1.93 · Balanced Tonal** (a balance check on the set of notes as a whole). If both look calm,
your progression will sound smooth.

**Buttons:**

- **Auto Smooth Voice-Leading** — one click re-arranges the notes inside each chord (same chords,
  different finger positions) to minimise jumping. Almost always worth pressing.
- **Copy Lead Sheet** — copies a text version of Module 7's lead sheet to your clipboard, ready to
  paste into a document, a DAW (digital audio workstation), or a rehearsal printout.

### 8. The four chord slot cards — your progression, up close

Middle-right card. Each of your four chords gets a card showing its name, a mini piano keyboard with
the notes lit up, and tools to control it.

The sample line produces **Dark drift · i – iv – VII – III** (99% Match):

| Slot | Roman numeral | Chord | What it does, in plain English |
|---|---|---|---|
| 1 | i | Cm | Home base — C minor, the dark tonic chord everything sits on |
| 2 | iv | Fm | A step away — the minor “away” chord that creates gentle motion |
| 3 | VII | A# | A lift — a brighter major chord that opens the sky |
| 4 | III | D# | Arrival — the relative major, a settled-but-bittersweet landing |

(The badge suggests **D minor** as an alternative home key; the app often proposes the key it thinks
fits your feeling best.)

**Per-card controls:**

- **Lock** — freeze this chord so future re-analyses and auto-smoothing leave it alone. Lock the
  chord you love; let the app play with the rest.
- **Root** — put the chord back to its standard arrangement (lowest note = the chord's namesake).
- **↺ Reset** — undo your edits to this slot and restore the suggestion.

**Transport row:** ‹ › step through the library, **Loop** repeats the progression, **Reverse** plays
it backwards (a classic way to hear a progression fresh), and **Snap A / Snap B** save and recall two
versions so you can A/B-compare (“is the sad version or the hopeful version better?”).

**SLOT #1 row — P / L / R transformations.** Music theory has three elegant ways to swap a major
chord for a related minor one (or vice versa) while barely moving your fingers. The app surfaces them
as one-click buttons:

- **P (Parallel)** — same root note, flip major↔minor. Cm becomes C major: same home, mood flips.
- **L (Leading-tone exchange)** — trade chords that share most notes, landing somewhere dreamier.
- **R (Relative)** — jump between relative major/minor partners (C minor ↔ E♭ major): the same notes,
  reinterpreted — the bittersweet “light through sadness” move.

**Voice-Led Next** suggestions (right side of that row) propose the smoothest possible *following*
chord — e.g. “G# 1 st · L” means “move one finger one semitone and you arrive.” **Reset** undoes the
transformation. A **HISTORY** trail underneath remembers every progression you've tried in this
session, so nothing is ever lost down a rabbit hole.

### 9. 19-Instrument Studio Engine — choosing how it sounds

Bottom-right card, left half. **Key Center** sets the home key (transpose everything up or down —
try D if C feels too low). The 19 built-in instruments:

Atmospheric Pad · Concert Grand Piano · Cathedral Organ · Vibraphone · Xylophone · Orchestral
Strings · Solo Cello · Contrabass · Concert Harp · Acoustic Guitar · Clean Electric Guitar · Choir
Aahs · Concert Flute · Clarinet · Bassoon · French Horn · Trumpet · Trombone · Tuba.

All 48 audio samples behind these voices are embedded in the single HTML file — no downloads beyond
the page itself.

Three more controls shape the performance:

- **Voicing** — *how the notes of a chord are spread out*: Natural (balanced default), Lush 9th /
  Spread (wide, dreamy), Open Drop-2 (airy, guitar-like gaps), Close Voicing (tight, cosy cluster).
- **Playback Feel** — *how the chord is played*: Expressive Strum (notes roll in like a harp swipe),
  Solid Block (all at once), Broken Arpeggio (notes trickle one by one), Rhythmic Pulse (gentle
  beat-driven bounce).
- **Tempo slider** — speed in BPM (beats per minute). 72 BPM in the screenshot: slow and reflective.
  Around 60 = heartbeat/resting; 120 + = energetic. The analysis *suggests* a tempo from your text's
  energy (Arousal), but the slider is yours.

### 10. Orchestral Bass Layer — the floor under the music

Bottom-right card, right half. A checkbox enables a second, low instrument playing the chord roots
underneath everything, with a **Bass ↔ Harmony** slider blending how prominent it is, and a choice of
**Contrabass, Cello, Tuba, or Bassoon**. A pad alone can float away; the bass layer is the floor the
harmony stands on. For the sample's dark progression, Contrabass blended toward the bass side is the
textbook pairing: warm haze on top, weight below.

### 11. Bidirectional MIDI & Reverse Affect — keyboards in, feelings out

Below the bass layer. **Bidirectional** means information flows both ways:

- **Connect Web MIDI** — plug in a real MIDI keyboard (the kind of controller musicians use) and play
  the progression live from its keys. Browsers that support Web MIDI only, please.
- **Import .MID** — drop an existing MIDI file (that's the standard digital sheet-music format) onto
  the page. The app reverses the process: it listens to the notes and *infers the feelings* — VAD
  scores and mood words — so a melody you found elsewhere gets an emotional label and matching chords.
- **Live playing** works the same way: hold notes on a connected keyboard and the app names the
  feeling of what you're playing, in real time.
- **Export .WAV (44.1k)** downloads your playback as a CD-quality audio file.
- **Export .MID** downloads the progression as a MIDI file you can open in any music software.

### 12. Optional 3-View Synesthetic Observatory — the feeling, as a picture

A collapsible panel (starts closed, motion stopped, so it never hijacks your screen) with three
optional visualisations — “synesthetic” meaning it shows feelings and sounds as sights:

1. **VAD Sphere** — your three feeling scores become a point/object floating in 3D space. Move the
   Sculptor sliders and watch it drift. A lovely way to *see* “more tense, less sad.”
2. **Sphere of Fifths** — pitch relationships arranged around a circle, so you can see how far apart
   two chords are harmonically (nearby = closely related, opposite = bold contrast).
3. **Hexagram Bloom** — the interval structure of your chord drawn as an unfolding geometric flower;
   symmetrical shapes tend to sound consonant/settled, spiky ones restless.

Completely optional — the music is identical with the Observatory closed.

### 13. Top-bar controls — Mirror, Drone, tuning, fullscreen

The buttons across the very top:

- **Mirror: OFF** — Ernst Levy's *negative harmony* in one click. It reflects your progression
  through an axis so major becomes minor and phrases move in mirror-image directions — the classic
  “same song, opposite emotional universe” trick. A **Mirrored** badge appears when active.
- **Drone: OFF** — a constant, meditative root note (built from 19 layered pitches across the
  octaves, keyed to your Key Center). Musicians drone under melodies to anchor them; toggle it for a
  contemplative floor under your progression.
- **12-TET / Just Intonation** — *tuning systems*. 12-TET is the piano's modern compromise tuning
  (the default; every key sounds equally “in tune”). Just Intonation uses pure whole-number frequency
  ratios (like 1 : 1.25 : 1.5) that sound sweeter within one key but can't change keys cleanly. The
  live readout shows the ratio of the chord you're on. Pick JI to hear how pure — and how different —
  your chords can sound; return to 12-TET for transposing freedom.
- **Fullscreen App** — the whole workstation goes full-screen (and an **Exit Full** button appears).
  Made for presenting or performing a progression without browser chrome in the way.

### 14. Verification Suite — the app tests itself

Tucked at the very bottom-right: **Verification Suite (320 Tests)** with a Run button. It checks the
app's own music maths — voice-leading distances, interval ratios, tuning behaviour — against strict
theoretical rules and reports a pass/fail tally (e.g. `320/320 PASS`). You never *need* it, but if you
are handing a lead sheet to anyone, running it first means the theory backs you up.

---

### 15. Song Arrangement — a 4-section structure

v25.0 added a **4-Section Song Arrangement Engine** on top of the single-progression view: instead of
one short journey, you lay out a full little song with a structure you control. The header reads
something like **4 Sections · 16 Bars · 64 Beats · 0:53 · Key: C** — four sections, 16 bars each,
64 beats total, and the resulting length in time.

- **4 sections** — the classic pop shape (e.g. verse → chorus → verse → chorus), or whatever arc you
  want. Each section gets its own chord progression drawn from the 428-progression library.
- **16 bars per section** — how long each section runs before it moves on. More bars = a longer,
  more developed section.
- **64 beats** — the total length (4 sections × 16 bars). This drives the playback length and the
  exported .WAV/.MID.
- **Key** — the home key for the whole arrangement (shown as e.g. C), so every section stays
  harmonically related.

It is the natural next step from Module 8: you build the four chords, then arrange them into a
song-shaped form rather than hearing a single pass.

---

### 16. Quad-App Live Bridge & Session

v25.1's headline addition: a **live bridge** that connects SentimentChord to other running apps and
sessions. The top badge reads **SEMANTIC EXPLORER & QUAD BRIDGE**, and the bridge panel shows a live
status dot plus the connected sessions, e.g.:

> Quad-App Live Bridge & Session — Agent Radio v18.2 · SONIC · CHROMA · psych-session-v1

Think of it as a shared nervous system: SentimentChord can hand a feeling or a chord idea to another
app (or receive one), so a session can move between tools instead of being trapped in one window.
The **Agent Radio v18.2** build (`agent-radio-v18.2.html`) is the primary peer — its
`sentimentchord_bridge_v1` chord stream stays fully compatible, and it also speaks `psych-bridge-v1`,
`chroma_psych_bridge_v1`, `psych-session-v1`, and the `#sc24=` patch alias. The **"Quad"** refers to
the four-way bridge surface; the **Session** part is the live, back-and-forth connection (it pulses
when a link is active, and sits still when it isn't).

Practical upshot: you can compose in SentimentChord, pass the result into a playback/visual app, and
keep the feeling live across the session rather than re-analyzing from scratch each time.

---

### 17. Psych Session / Tri-App Psych Bridge

Alongside the Quad bridge, v25.0 added a **psych-session** path — a bridge built for
psychology/therapy-style sessions (the `psych-session-v1` endpoint you see in the Quad bridge). Where
the general Quad bridge moves chords and feelings between apps, the **Tri-App Psych Bridge** is the
three-app variant tuned for that use case: it wires up three connected apps around a shared
emotional/psychological read of the text, so the session stays consistent across all three.

It sits alongside the Quad bridge as a specialized mode — use the general bridge for multi-app
composition, the psych bridge when the session is explicitly about the emotional/psychological arc.

---

## Related labs (referenced & related)

Two companion single-file builds share this `psych-session-v1` / bridge contract and are hosted
here as standalone artifacts — the "music / Agent Radio related" group (distinct from the percussion
modules in `percussion-labs`):

- **[sonic-psych-lab-v13.1.html](https://agenticocho.github.io/sentiment-chord/sonic-psych-lab-v13.1.html)** — SONIC-PSYCH LAB v13.1: Quad-App psych-session-v1 parity,
  dual-channel live bridge, and Agent Radio v18.2 forensics (1,022,866 B).
- **[chroma-psych-lab-v13.1.html](https://agenticocho.github.io/sentiment-chord/chroma-psych-lab-v13.1.html)** — CHROMA-PSYCH LAB v13.1: Quad-App psych-session-v1 parity,
  dual-channel bridge, and Solar Skyspace sync (908,330 B). The one color module, still
  Agent-Radio and music-psych related.

Both are self-contained (no CDNs, no embedded audio) and speak the same channels as v25.1, so they
can be bridged in alongside this build.

---

## A worked example, start to finish

Using the default line — *"The autumn rain falls quietly across the empty street, a lonely shadow of
a fading memory"* (exactly what the screenshot shows):

1. **Analyse.** Feelings come back low everywhere (V 0.33, A 0.37, D 0.37) → the app labels it
   **Sad + Neutral (58/42)** and suggests a gentle 72 BPM.
2. **Words → chords.** Chips pair *rain/memory* with Asus2 and *empty/lonely/shadow* with Dm7.
   Pin **rain → Asus2** if you want that hushed colour as your home.
3. **Pick a journey.** The Explorer's top match for this darkness is **Dark drift · i – iv – VII – III**
   (99% Match) — in C: **Cm → Fm → A# → D#**, a slow climb from minor gloom to a bittersweet major
   landing. The brightness graph shows exactly that: flat, flat, rise, hold.
4. **Smooth & copy.** Press **Auto Smooth Voice-Leading** (52 st total movement, most fingers barely
   move), then **Copy Lead Sheet** for your notebook:

   ```
   Cm                Fm                A#                D#
   The autumn rain   falls quietly     across the empty  street, a lonely shadow…
   ```

   …with each chunk of lyric sitting over the chord that was chosen to carry it.
5. **Sound it.** Studio Engine: Key C, **Atmospheric Pad**, Natural voicing, **Expressive Strum**,
   72 BPM, plus the **Contrabass** layer blended toward the bass. Press Play.
6. **Make it yours.** Nudge **Weight (D)** up for a heavier ending, try the **P** transformation on
   slot 1 (Cm → C major) to hear the same line turn hopeful, or snap-save both versions and compare.
7. **Export.** Download the .WAV for sharing, or the .MID to arrange properly in your DAW.

---

## Music words, translated

A pocket glossary for every term above (and the ones on screen):

| Term | Means |
|---|---|
| **Chord** | A small handful of notes played together (usually three or four). |
| **Progression / cadence** | A short sequence of chords — the harmonic “journey” of a phrase or song section. |
| **Key** | The home base the music keeps returning to (C, D minor, G…). |
| **Major / minor** | The two basic chord flavours: major = bright/open, minor = dark/closed. |
| **Tonic** | The home chord of a key — the one that feels like “rest.” |
| **Voicing** | Which notes of a chord are played, in which order/octave — same chord, different arrangement. |
| **Voice-leading** | How smoothly notes move from chord to chord; minimal finger-jumping = smooth. |
| **Semitone (st)** | The smallest step between piano keys (white→next black). Distances are measured in these. |
| **BPM** | Beats per minute — tempo. 60 = one beat per second. |
| **Roman numeral** | Scale-degree shorthand (I, ii, V…) so a progression can be played in any key. |
| **Lead sheet** | Lyrics with chord names written over the right words — the universal songwriter's shorthand. |
| **MIDI** | The standard digital format for notes (“play this, this long, this hard”) — not audio. |
| **WAV** | Uncompressed audio file (here, CD-quality 44.1 kHz). |
| **12-TET** | The piano's standard tuning: 12 equal semitones per octave, works in every key. |
| **Just Intonation** | Pure-ratio tuning (1:1, 3:2…) — sweeter in one key, can't modulate. |
| **Negative harmony (Mirror)** | Reflecting a progression so majors become minors and contours flip. |
| **Drone** | A constant sustained root note underneath everything. |
| **DAW** | Digital Audio Workstation — music-making software (GarageBand, Ableton, etc.). |

---

## Running it locally

Everything except the CDNs lives in the one file:

- **Easiest:** open `index.html` in any modern browser. (Audio samples are embedded, so it works
  offline apart from the four CDN libraries below.)
- **Better (recommended for MIDI/file features):** serve the folder over HTTP, e.g.

  ```bash
  cd sentiment-chord
  python3 -m http.server 8000
  # then open http://localhost:8000/
  ```

CDN dependencies (loaded at runtime, so internet is required for those): Tone.js (audio engine),
Tailwind CSS (styling), Three.js (the 3D Observatory), and Google Fonts (Inter / JetBrains Mono).

## Notes & requirements

- **One file.** `index.html` (about 12 MB) contains the entire app, including 76 embedded audio
  samples. There is no build step and no server code.
- **Sound needs a real click.** Browsers block audio until you interact; press **Play** yourself.
  Headless/automated playback stays silent by design.
- **Web MIDI** works only in Chromium-based browsers with a connected device; importing `.mid` files
  works anywhere.
- The app validates its own theory maths: open the **Verification Suite** (bottom-right) and run all
  320 tests before performing anything.

## Licence

MIT — see [LICENSE](LICENSE). Use it, remix it, ship it; attribution appreciated, not required.


---

## v26.0 — what changed

v26.0 adds a mastering and metrology engine, a mix critic, per-section tempo ramps, and a
reverse-affect analysis upgrade, while keeping the single-file, zero-build, `file://`-safe
architecture, the 19 instrument banks, 428 progressions, 6,394 GoEmotions words, 56 Jamendo VA
tags and the quad-app `psych-session-v1` bridge intact.

### Mastering and loudness (Module 7 export)

`SC_MasterEngine` measures the rendered stereo Float32 PCM before `.WAV` encoding, using
ITU-R BS.1770-4 integrated loudness, 4× oversampled true peak, PLR, LRA and a clipped-sample count.

| Profile | Target LUFS | True-peak ceiling | Character |
| --- | --- | --- | --- |
| `raw` | bypass | — | bit-exact parity with v25.1 renders |
| `streaming` | -14.0 | -1.0 dBTP | gentle 2:1 glue, 80 Hz / 10 kHz tilt |
| `club_dj` | -9.2 | -1.0 dBTP | punchy glue, controlled low-end tightening |
| `film_score` | -18.0 | -1.5 dBTP | wide dynamic-range preservation |

A QA badge reads `SHIP | POLISH | FIX` from true peak against its ceiling, the clipped count, and
the ±1.0 LU target tolerance. `Stems .ZIP` exports stay strictly raw and pre-master, so the raw
stems and the mastered stereo bounce remain cleanly separated.

### AI Ears mix critic

`SC_runMixCritic` returns a `MixCriticReport` (`overall_score` 0–100, a `SHIP | POLISH | FIX`
verdict, the checks that fired, and suggested patches) across six checks: silent-track guard,
dead-gap guard, low-interval-limit mud, Bark vocal masking, sensory roughness / voice-leading leaps,
and headroom with sub clarity. Patches are undoable and a strict no-op filter guarantees no patch
is emitted where `suggested === current`. A compact pill plus collapsible drawer offers one-click
self-heal, which re-scores immediately and stays safe through the existing undo/redo history.

### Tempo map, transitions and sub-ducking

Each of the four arrangement sections can carry a `sectionBpm` override and a `rampCurve` of
`step`, `linear` or `scurve`, defaulting to the global BPM when unedited. `barToSec` /
`localBpmAt` drive live Tone.js playback, offline rendering and Type-1 `.MID` `0xFF 0x51` tempo
meta-events, so a DAW inherits the ramps. Deterministic seam transitions (`riser`, `tape_brake`,
`drum_fill_lift`) attach to section boundaries, and a `<120 Hz` kick-to-bass sub-duck
(15 ms attack / 110 ms release, up to 2.5 dB) engages when percussion and bass are both active,
bypassed in dry stem exports.

### Reverse Affect v3

Import analysis gains a multi-hypothesis tempo-ratio disambiguator (0.5× / 0.75× / 1.0× / 1.333× /
2.0× with a `ratio_ambiguity_flag` and one-click snap), a rolling 8-bar modal scorer for Major,
Natural Minor, Dorian and Mixolydian with mid-song modulation detection and Camelot output, and a
low-band NMS / octave-fold dedup before Viterbi chord decoding.

### Camelot, mashups, Moeller

The modulation bridge offers `Fuzzy` (strict ±1 Camelot / relative major-minor) versus `Bold`
(+2 energy / +7 harmonic lift) targeting, and the Song Vault gains a "Mine Mashup Pairs" tab scoring
cross-pairs on tempo lock, modal harmony, lyric-anchor overlap and affect contrast, with
`Resonant` versus `Ironic Clash` modes and a one-click "Load Pair as Verse + Chorus".
Percussion gains a Moeller Down/Tap/Up accent contour with ghost snares and an optional auto seam-fill
that builds a one-bar turnaround into higher-arousal sections.

### Patching and verification

`#sc26=` serialises `masterPreset`, `sectionTempoMap`, `seamTransitions`, `subDuck`,
`camelotRiskMode` and `moellerFills`, and decodes all prior `#sc25=` through `#sc12=` links cleanly.

The verification suite now runs **352 tests**, extended from 320 by 32 new ones covering the
metering engine and its four profiles, the six-check critic and self-heal, the tempo map and
sub-duck, Reverse Affect v3, Camelot and the mashup miner, Moeller and seam fills, the `#sc26=`
round-trip and legacy-hash compatibility, UI mounting, and export provenance. It was run headless
in Chromium against the deployed build: **352/352 PASS, no console errors.**
