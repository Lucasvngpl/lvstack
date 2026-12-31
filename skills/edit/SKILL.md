---
name: edit
description: Edits Lucas's one-take Instagram reel in the Edits app through the metapilot-native MCP tools - cuts dead space and bad takes, then adds images, zooms, sound effects and B-roll he signs off on topic by topic. Can also regroup multi-file, multi-take sessions into script order as lossless pieces. Use when Lucas types /edit with one or more raw video files, or asks to cut/edit a reel or talking-head take, or to put his takes in script order.
---

# /edit - one-take reel to an edited Edits timeline

Lucas films one long take (pauses, retakes) and runs `/edit <file>`.
You build the edit in the Edits app with the `mcp__metapilot-native__*` tools; he watches it live in Edits.
Music, captions and title text are **his** - don't add them unless he asks (on the concepts reel he asked for captions, then took them back to do himself); he adds them in Edits after your handoff.
The exception is the @lvhacks talking-head style (REFERENCE.md), where captions and section headers are part of the look, and since PIL-335 (2026-12-15) every talking reel's Modern Bold captions and CTA card; offer them at the Format topic and drop them if he says so.
Since 2026-12-31 the default style also gets one or two big title lines, hard cut in and out (REFERENCE.md "Default reel style"); propose the wording and let him approve it.

Script: `S=~/.claude/skills/edit/scripts/reel.py` (run with `python3 $S ...`).
Taste rules and Edits facts: [REFERENCE.md](REFERENCE.md) - read it before step 3.

## Hard rules

- **Edits only reads and writes under `~/Movies`** (sandbox). Work dir `W=~/Movies/reels/<file stem>`.
  Copy every raw take, image, B-roll clip and SFX there first with `cp -c` (an APFS clone: instant, no extra disk).
- Before each batch of changes, check `appState` is `editor` and `state.projectTitle` is this reel's project, and check the `projectId` every `saveProject` returns. Someone can open another project mid-batch: on the concepts reel a delete and an add landed in his other project.
- Use the named tools only. Never the raw input actions (tap, drag, keystroke) and never `screencapture`.
  To see the edit, use `captureFrame` / `frameSheet`; they render only the composition.
- Once Lucas has touched the project, run `elements` and ask before deleting or rebuilding anything you didn't place.
- `saveProject` after each applied step.
- **Every inserted image (proof shots, memes, reaction pics) goes in plain: upright, square corners, no white border or outline, no pop animation, hard cut in and out.** He corrected tilted, bordered pops twice (Nov 2026, Dec 2026); details in REFERENCE.md "Images".

## Workflow

1. **Set up.** `mkdir -p $W`, `cp -c` the raw file(s) in, read the frame rate with `ffprobe`.
   Then `newProject`, `renameProject` to the file stem (its id is in `projects`), `setFrameRate` to the source rate (the default is 60).
   **One file:** `addMedia($W/<file>, audioKind: "")` puts the raw take on the main track at 0, so timeline time = source time until you cut.
   **Several files** (one per session, e.g. `IMG_2390.MOV ... IMG_2396.MOV`): don't add them yet.
   Join them in recording order for analysis only: `ffmpeg -f concat -safe 0 -i list.txt -map 0:v:0 -map 0:a:0 -c copy $W/master.mov`.
   The master's audio and times are fine; its picture decodes green after clip 1, so never cut, preview or deliver from it.
2. **Analyze.** `python3 $S analyze $W/<file> $W` prints every speech chunk (`C###`, source times, text). Too few/many chunks: retry with `--noise -45` / `--noise -30`.
2b. **Resequence offer (multi-take sessions).** When the footage runs the script more than once (several files, or one file with full passes), ask via AskUserQuestion before the paper edit:
   "Want the raw takes regrouped into script order first, so you can pick takes by hand in Edits?"
   Options: "Yes, regroup by script line (Recommended)" / "No, go straight to the paper edit".
   If yes:
   - Map every chunk to a script line; false starts belong to their line, off-script warm-ups go in `extras`.
   - Write `$W/resequence.json` (format in the script's docstring, `out` = `$W/script-order`) and run `python3 ~/.claude/skills/edit/scripts/resequence.py $W/resequence.json --dry-run`.
     If it reports cuts landing inside a take, move the boundary chunks to a neighbouring line (two lines said in one breath stay whole under the first) and re-run.
   - Run it without `--dry-run`. Output: numbered pieces `NNN_lineXX.mov` in `$W/script-order/`.
   - `addMedia` each piece in name order; the magnetic main track butts them end to end in script order.
   - Deliver exactly that: every second kept (he trims silence himself), no labels, no re-encode, no preview renders, no single joined file.
     Pieces are the only lossless form - see "Multi-file footage" in REFERENCE.md before offering anything else.
3. **Paper edit (approve before cutting).** Group chunks into script lines. For each line pick the cleanest *complete* take - fluent, no stumble, best energy. **Don't assume the last take is best** (on his first reel he kept take 2 of 6).
   - Drop false starts, partial takes, mid-sentence filler, and Whisper junk (e.g. "Thank you." on a 0.5s chunk).
   - Audit every kept take for repeats before showing the table: Whisper folds "I personally, I personally love" into one long word on anything over ~3s (both `small.en` and `medium.en`), so transcribe 3s windows (1.5s hop) with `medium.en` and flag back-to-back repeated words; confirm on the 20 ms level envelope (two bursts with a gap). He caught two I had missed on the concepts reel. If Edits' own captions show a repeat, believe them.
   - Trim inside a chunk with word times from `$W/transcript.json`; keep ~0.08s before the first word and after the last. After cutting, run the edge check in REFERENCE.md "Timing" (clipped trailing "s" and soft onsets), and give the first word ~0.2s of lead-in.
   - Tighten pauses inside a kept take: `analyze` only splits at 0.4s, so find shorter ones with `ffmpeg -i $W/source.wav -af silencedetect=noise=-35dB:d=0.25 -f null -` and split the `keep` range around each (same pads). Keep a longer beat only where he pauses on purpose, and mark it in the table.
   - Flag lines that slow the video down (e.g. "let me let you in on a little something") as suggested cuts.
   - **Hook check:** the first kept sentence is the hook (rules in REFERENCE.md "Script and hook notes"). If it misses, offer a stronger line from later in the take to move to the front, or a one-line re-record; never rewrite his words.
   - **Runtime:** put the cut's total length in the table. Over 90s, propose cuts (filler and side points first) to get under.
   - Show Lucas a table: line, kept take, alternatives, and dropped chunks with the reason. Ask him to approve or swap via AskUserQuestion.
   Then write `$W/plan.json` (`source`, `keep` = list of `[start, end]` in play order; format in `reel.py`'s docstring) and cut:
   - `splitAt` the raw clip at every `keep` boundary (source seconds).
   - `selectById` every piece outside `keep` (`addToSelection: true` after the first), then `delete`; the magnetic main track closes the gaps.
   - If the play order differs from source order, `reorderClip` the pieces.
   - Plain cuts only: no clip transitions unless he asks.
   - Check `clips` against the plan's durations, `saveProject`, and ask him to watch the cut in Edits.
   To change the cut later, rebuild in a fresh project from `plan.json` (a few calls), and delete the old project only once he okays it.
4. **Cut-timeline words.** `python3 $S words $W/plan.json $W/transcript.json` writes `$W/cut_transcript.json`. Every overlay, zoom and SFX time comes from this file.
5. **Grill, one topic at a time** (AskUserQuestion, recommendation first, concrete timestamps + spoken words). Record each answer in `plan.json`, apply it with the calls in REFERENCE.md "Edits facts", then `captureFrame` the new moments and look before asking him to watch. Topics:
   - **Format:** voiceover, talking head, or a mix of both: the three modes in REFERENCE.md "Default reel style" (@swerikcodes, Lucas 2026-12-31), the default for any explainer, build or list reel. Ask for the B-roll folder and screen recordings (see "B-roll mode"); for a series part, follow REFERENCE.md "Series parts" (relatable first).
     On @lvhacks reels, add the @allenvert layer on top (REFERENCE.md "@lvhacks talking-head style"): hook title, section headers with line icons, drawings and characters, and the "Comment <word>" end card, from `scripts/lvhacks.py`.
     If the take has headroom (head top at y 40% or lower), offer the panel behind his head (REFERENCE.md).
     Every talking reel, @lvhacks style included (Lucas, PIL-335, 2026-12-15; REFERENCE.md "Safe zones, Modern Bold captions and the CTA card"): captions in Edits' Modern Bold, 3-word phrases with the spoken word yellow, at the height "Default reel style" gives, every overlay inside the safe zones (wide screen cards excepted), and the reel ends on a CTA card with Shutter one frame after it appears.
   - **Images:** propose a list `time - word - image - source`. Only real, specific proof (his screenshots, real posts, logos, data rendered from real sources). Never pull posts or screenshots through his logged-in accounts (browser automation can get them banned); ask him to drop what you can't get into `$W/assets/`.
   - **Zooms:** the pattern in REFERENCE.md; confirm the emphasis moments.
   - **Sound effects:** from `~/reels/audio` (Bing, Bounce, Click, Magic Reveal, Riser, Shutter, Shutter 2, Typing, Vine Boom, Woosh), only on visual events.
   - **Other edits:** lines to cut, pacing, the ending. Suggest 2-3 title hooks in his format - suggestion only, he adds text.
6. **Review.** Export it yourself (settings in REFERENCE.md) to `$W/<stem>-v<N>.mp4` and poll `exportStatus` until `complete`. Then check:
   - frames: `ffmpeg -i X -vf "fps=2,scale=180:-1,tile=10x4" sheet%02d.jpg`, then read the sheets
   - loudness: `ebur128`
   - transcript: `npx -y hyperframes@0.8.96 transcribe`, plus the 3s-window repeat sweep on the export's audio
   - glitches: no black frames (`signalstats` YAVG on the top half), no scene cuts under 0.12s apart (one- to three-frame flashes at layout changes), and both frames at every layout edge
   - beat gaps: list every stretch over ~4s with no visual change (a cut, zoom step, overlay or B-roll in/out; captions don't count) and offer a zoom step or jump cut on a pause inside it. Never fill one with an image, and leave his most personal lines alone (his call, 2026-11-30, from a creator's "change something every 2s" tip).
   - first 3 seconds: his face reads by ~3s with no text or card over it, and what's on screen illustrates the spoken hook (from Aiden Johnston's reel-studio rubric, Lucas picked it 2026-12-14).
     Build or demo reels: the finished thing, working, is on screen by 2.3s, before any how-to (@kaylanrupa, Lucas 2026-12-26).
   - safe zones: eyes near the top-third line, captions at one height and never under a card, nothing in the outer frame or the right column below mid-height (REFERENCE.md), and the CTA card's Shutter one frame after the card.
   - visual vs word: flag any image or B-roll showing something other than what he says at that moment, and any dense card (list, chart) whose items appear before he names them.
   Report a short fix list: images off their word, captions/images overlapping, dead air, awkward first/last frames.
7. **Loudness.** Once he's added music, captions and title, export again with the same settings and run `python3 $S loudnorm <export>`.
   It writes `-final.mp4` at -14 LUFS (video copied, no quality loss); that's the file to post. Posting straight from Edits skips this fix.

## B-roll mode (voice over footage)

- Follow REFERENCE.md "Default reel style", mode 1 (voiceover) or mode 3 (mixed with talking head).
- List and probe his B-roll, look at one frame of each clip, then pair shots with script lines (a literal match beats a pretty one).
- Optional hook montage: the first 1.5-3s flashes 4-6 shots at 0.3-0.5s each, with Shutter or Woosh. After that, one shot per sentence or idea; under a screen card, hold the same shot.
- B-roll overlays are full frame (`scale` 1.0, `x` 0.5, `y` 0.5) and muted. Screen cards go on a track above them, sized as in REFERENCE.md. His face can come back for the most personal lines.
- In `plan.json`, a `.mov`/`.mp4` overlay is B-roll. Use `src_start` to choose which moment of the clip plays.
