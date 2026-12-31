# /edit reference - Lucas's taste and Edits facts

Learned on his first reel ("why you shouldn't rush what you're building", project 0925, Sep 2026).
His style reference was an Instagram talking-head reel with small literal images under the face.

## Images

- **Proof, not decoration.** Every image is a real, specific thing tied to the word being said: his screenshots, real posts, the actual logo, a chart drawn from his real data.
- **Never stock metaphors.** Tunnels, hourglasses, pottery, crowds, old trees and running tracks all got cut as "off/weird/unnecessary". If no real image exists for a line, leave his face on screen.
- Long face-only stretches are fine, especially on the most personal lines. Captions (his job) carry them, and past ~4s a zoom step or jump cut keeps them moving (SKILL.md step 6 "beat gaps").
- Placement: chest height, `x 0.5, y 0.7`. Photos `scale 0.46`. Wide or text-heavy cards (posts, graphs) `0.6-0.7` so they're readable on a phone. Logos `0.3`. A small crest top-left (`scale 0.15`, `x 0.24, y 0.275`) worked.
- Hard cuts in and out, no animations. Each image lands on its word and holds 1-3s.
- Upright (no tilt), square corners, no white outline or border, no pop or scale animation; tilted, outlined, animated images are an AI-edit tell (creator tip, Nov 2026).
  This covers meme and reaction-pic inserts too: on Riley's street interview (2026-12-08) a tilted, white-bordered pop got "no white borders, doesn't need to be angled".
  The only rounded corners allowed are the app's own UI cropped from a real screen (a Pilot show header), since that is the interface itself.
- Fast "everyone is winning" montage: 3 posts at 0.5s each, a Shutter click on each.
- Data you can render yourself beats a screenshot that's gone. Example: GitHub contributions via `gh api graphql` (`contributionCalendar`), drawn in GitHub dark style with PIL at 2x.
- Free generic images (only if Lucas asks): Openverse API, `license=cc0,pdm`.
- Logos: Simple Icons serves official single-colour brand SVGs with no key at `https://cdn.simpleicons.org/<slug>` (`/<slug>/white` for white); a full-colour logo comes from the brand's press kit.
- Top proof card (Aiden Johnston's GitHub card, Lucas liked it 2026-12-14): a real page screenshot at full canvas width, top edge at ~0.155 and bottom at ~0.37 of the height, so it covers the background above his head and leaves his face and the caption band clear.
  Hard cut in on the word that names it. Rounded corners are fine (it's real UI); his card has a soft shadow, but leave it off unless Lucas asks, since he rejected drop shadows on labels.
  For a public page, `npx hyperframes@0.8.96 capture <url> --skip-vision` screenshots it logged out (desktop width, so crop the strip you need); never capture through his signed-in browser.

## Sentence cuts and tier lists (@mirkovicdev, Lucas 2026-12-16)

Study: `docs/references/script-study/creators-mirkovicdev.md` in the Pilot repo; framing sheet `~/Movies/reels/script-study/exports/mirkovicdev-framing.jpg`.
- Talking heads get a jump cut at every sentence boundary, on the pause between sentences (his median shot is 3.4 s); a sentence that runs past ~7 s gets one more cut on a breath.
- Tier-list reels: no zooms at all, every shot at scale 1.0 (jump cuts included), so the tier card never moves; the card's layout is in the study note.

## Zooms (talking-head clips)

- **No zoom on the opening clip.** He asked for it removed.
- Alternate jump cuts between 1.00 and 1.06-1.08, so cuts look deliberate.
- Punch in to 1.12 on a lean-in line. Step up 1.04 -> 1.08 -> 1.12 on a list ("my taste, my values, my judgment").
- Slow push 1.00 -> 1.06/1.10 on a heartfelt line or the closer.
- Cap 1.12 for 1080p footage; beyond that the upscale looks soft. 4K footage holds 2.0 (a push onto a laptop screen in the jarvis skit opener, which he picked over keeping it wide).
- In `plan.json` a step is two keyframes ~1 frame apart: `[[2.90, 1.0], [2.92, 1.04]]`.

## Label / emoji style (tools-workflows-agents reel, Nov 2026)

- His style reference there: yellow heavy-italic keyword label above the head per section, sub-lines that build ("= context / + decision making / + tools"), and an emoji row that grows one icon per spoken example; logos on product names. Rendered as one transparent label video (`labels.py`) because Edits text can't do the outlined look.
- Fill any stretch over ~6s with no new visual beat with the same emoji language (e.g. a step row for a process sentence). No diagrams, no new styles.
- When no emoji exists for a word (oven, blender), draw a simple icon rather than substitute a wrong emoji; he flagged fire/cup as "don't fit" and two near-identical tray emoji as "same icon twice".
- Reuse the renderer: `~/Movies/reels/tools-workflows-agents/labels.py` (+ `icons.py`). PIL can't shape ZWJ emoji (chef), so pre-render those with AppKit. States go into one HEVC-with-alpha .mov (`hevc_videotoolbox -alpha_quality 0.9 -tag:v hvc1`) added as a full-frame overlay.

## Bottom-card style (his look since the IMG_3610 concepts reel, Nov 2026)

References in `~/Movies/reels/IMG_3610/ref/`: `main/` (5 AI concepts: white cards over the chest, his favourite), `style/` (5 Claude Code tools: split screen), `tools/` (7 tools: real screen recordings, too many SFX and big yellow serif words).
Where it landed after four rounds: `main/`'s layout and restraint. He tried and rejected `style/`'s split screen ("I don't like the top half style") and section number tags.
- Layout: his face stays full frame the whole time. Every visual is one card rising from the bottom edge like `main/`: rendered at 1080x1102, `addOverlay` x 0.5, y 0.828, scale 0.6 (648x661, top edge at y 0.656). His own Edits captions sit at ~0.62 of the height, so a bigger card (0.68, top 0.61) runs under them; he asked for smaller. Keep card content in its top ~75%: Instagram's caption overlay covers the bottom of the screen.
- Concept diagram cards (`cards/mcp3`, `cards/rag3`, shared `ref1.css`): big bold title + small gray expansion ("MCP" / "Model Context Protocol"). With section labels on, the card drops its title so the word isn't on screen twice: the expansion becomes a 46px dark header and the diagram moves up 110px inside a wrapper div (`cards/mcp4`, `cards/rag4`). Never shift with the CSS `translate` property: GSAP folds it into its own transform on every element it animates, so only the static wires moved and the boxes stayed put (he caught it). Check moved cards at full size, mid-animation and at the end. The rest: white chips with hairline borders, the key node solid black, thin gray connectors, line icons, an optional one-line takeaway. Each element lands ~0.1s before its word.
- Screen cards (`cards/build_recs.py`, `CARD_H`): his real stills at the top of the card, the rest filled with the still's own bottom colour; pans, hard cuts, rings and highlighter bands keyed to words.
- Clean like `main/`: no captions from me (he adds his own in Edits), no SFX (he removed the clicks), music is his. A card shows only while its idea is being said: the PILOT_PSYCHOLOGY.md card starts at "One of my favorite examples", not on the general line before it.
- What he cut on the concepts reel: a "1% of 100" grid, numbered 1-4 tiles, .md doc icons, an agent -> work -> check row, three-limitation icons, a closing recap with a comment box. Only two kinds of visual earn screen time: real screens from his work, and one diagram that explains the core concept (MCP, RAG). No number tags. Leave the face full frame otherwise.
- Title hook (he asked for one "like main/"): white SF Pro title (80px, 750, `font-stretch: 125%`, top 282px), a yellow condensed serif parenthetical under it (Times New Roman 66px, scaleX 0.8; #e8b44c with a 3px #1c1814 outline and no shadow to match the section labels; thicker eats the thin serif: `-webkit-text-stroke` + `paint-order: stroke fill` works in the renderer), and a small pixel character beside it that reacts to the hook's words (blinks, sweats on "cooked", smiles on "get ahead"). Full-frame alpha overlay from 0 until the first concept. Use his own character (a retro computer), not `main/`'s robot. Source: `cards/hook2`.
- Section labels (christyyao style, he asked for them): one word per concept (MCP, MARKDOWN, EVALS, RAG) at the top in SF Pro Black Italic (`SFNSItalic.ttf`, 900, `font-stretch: 125%`), sampled from her reel: fill #e8b44c, warm near-black #1c1814 outline about 6.5% of the cap height outside the letter (SVG `<text>`, 15px stroke, `stroke-linejoin: round`, `paint-order: stroke fill`), no shadow (he called out my drop shadow: "hers don't have box shadows"), one shared size (the one that fits the longest word in 900px), baseline y 408. Transparent 1080x1920 PNG stills (`cards/labels`, snapshot) added with `addOverlay` and lengthened with a negative right trim; hard cut in on the spoken word, out at the section's last clip edge, nothing during a transition beat like the traced 2.
- Pace: ~4 words/s, no gap over ~0.2s, a quiet bed under the voice.
- Real work beats animation: whenever a screen from his own work exists (Linear, his repo's files, a PR with its Greptile review), he records it and it goes in the panel. Animate only pure concepts.
- If he asks for captions again, match `main/`, measured: SF Pro bundled from `/System/Library/Fonts/SFNS.ttf` (the renderer swaps system-ui for Inter), 47px, weight 700, `font-stretch: 125%`, `"opsz" 17`, letter-spacing -0.055em, word-spacing -0.06em, white, soft shadow, no box. Lowercase as spoken, no punctuation (keeps 1%, psychology.md, I, acronyms, product names). 2-4 words. Chest height (top 1164px) full frame; just under the panel edge (top 986px) in split. A caption crossing a layout change is cut there, and every edge is snapped to frames. Built by `~/Movies/reels/IMG_3610/captions/build.py` (one fixed spot just above the card line, top 1094px).
- Drawing what he traces in the air ("Number 2"): track the fingertip with Apple Vision (`VNDetectHumanHandPoseRequest`, a 30-line Swift script over 30fps frames). Facing the lens, his trace is mirrored for the viewer, so flip that clip (`setFlip`, he approved) and fit a Figma-style vector (blue #0d99ff path, square anchors, bezier handles, then a selection box + size label) to the tracked points and times. Source: `cards/figma2`.
- HyperFrames: a `strokeDashoffset` reveal on a long SVG path rendered blank for its first half. Grow a polyline sampled with `getPointAtLength` from a tweened progress value instead.
- Screens from his work: the Claude-in-Chrome window sits off-screen, so `screencapture` can't film it. Capture real stills with the `zoom` action instead (a 620x551 region comes back ~1165x1036, right for the panel) and animate pans, hard cuts, rings and highlighter bands in HyperFrames (`~/Movies/reels/IMG_3610/cards/build_recs.py`). Blur his email (Linear activity rows show it). Narrow GitHub markdown with CSS (`article.markdown-body` max-width 560px) so lines wrap inside the crop. Move the cursor out of the region first.
- Edits `generateCaptions` after many splits repeats a word on 1-3 frame clip slivers ("Finally," / "answer") and drops the last word, another reason to render captions. But its "I personally I personally" was a real repeat in the take, not a bug: check its repeats against the audio before dismissing them.
- HyperFrames gotchas: a font outside its auto list needs a bundled `@font-face` file (DIN Condensed is in `/System/Library/Fonts/Supplemental`); each panel folder needs its own gsap/css/font copies; to move a highlight arc along an SVG circle, rotate it with `svgOrigin` (dashoffset on `<circle>` lands in the wrong place).

## Panel behind the head (@kaylanrupa, Lucas 2026-12-26)

Seen in 5 of 7 of the creator's reels; study and frames in `~/Movies/reels/kaylanrupa-study`.
- Only when the take has headroom: head top at y 40% or lower. IMG_3610 has it at 25%, too high, so tell him while he is still filming.
- Panel x 11% to 89%, y 11% to 47%, his head overlapping its bottom edge by about 4%. It is wider than the usual image box on purpose; keep its text inside x 14% to 86%.
- Two overlays: the panel, then the cut-out above it (`python3 scripts/cutout.py <clip> <start> <duration> out.mov`, about 4s per second of video; SDR only). Captions stay under the chin.
- It opens from a thin line in 0.2s, then its content changes on the spoken word while the shot runs uncut.
- Not yet tried inside Edits: on the first reel, check with `captureFrame` that the cut-out lines up with the take under it, before building the rest.

## Carousels for @lvhacks (@kaylanrupa, Lucas 2026-12-26)

Rendered images, not an Edits project; start from `~/Movies/reels/lvhacks-do-both/render.py`.
- Cover: a 2-3 word headline across about 88% of the width, his cut-out head overlapping its baseline, one small handwritten line above it. Photo pixels stay unedited.
- Instagram slides can be silent 4-8s loops: one small element moves, the text never does. Not checked on TikTok.
- At least one pair of slides shares a sentence, or a line that crosses the edge.

## @lvhacks talking-head style (@allenvert reference, 2026-12-14)

Since 2026-12-31 this supplies the title, section headers, end card, drawings, animations and characters on @lvhacks reels; cuts, pacing, screen cards and captions come from "Default reel style" (@swerikcodes) below.

Lucas loves this look for his @lvhacks talking-head reels only (Pilot and client content keep their own rules): "very simple but with fun little splashes of personality".
Reference: @allenvert's holiday tech gift guide (110s, 47 cuts) in `~/Movies/reels/lvhacks-style/ref/` (`ref.mp4`, full frames, crops, `watch/` sheets and transcript).
Proof clip he was shown: `~/Movies/reels/lvhacks-style/lvhacks-style-demo-v3.mp4` (Edits project "lvhacks-style-demo").

- In this style, captions and section headers are part of the look, an exception to "captions and title are his": offer them at the Format topic, and drop them if he says so.
- Place everything relative to his face, not by the reference's absolute numbers (allenvert sits higher in frame): header above his head, caption just under his chin, cards on his chest under the caption and clear of Instagram's bottom UI.
- Designed cards and pills are the only things that animate. Real photos and screenshots still follow "Images": plain, square corners, hard cuts.

**Section header**
- Instrument Serif Regular (Edits: `InstrumentSerif-Regular`), white, sentence case, numbered ("1. MCP servers"), centred. It matched at scaleX 0.96; Times needed 0.74.
- `addText` size 29 at position (0.5, 0.222): about 61px caps at 1080 with the baseline at y 0.237. Standalone text renders about 2.94x larger than caption sizes, so size 85 wraps.
- Hard swap on the cut where the section starts, held for the whole section.
- A thin white line icon above it (about 68px tall at 1080, centre y 0.18) picked from the section's subject (plug for MCP). It draws itself stroke by stroke over 0.4s, then a 4-point sparkle on its left and a dot on its right twinkle.

**Spoken captions** (Edits captions, styled by hand)
- `generateCaptions`, `setCaptionStyle` "Simple" (shows the whole phrase; "Short Hard Cut 2" goes word by word), then `splitCaption` into 2-4 word phrases at word boundaries.
- Per phrase: `setTextFont PlusJakartaSans-ExtraBold`, `setTextStyle` size 68 `#FFFFFF`, `setEmphasis outline #00000040`, `setTextPosition` y just under his chin (0.615 on the IMG_3610 framing).
  The reference is Plus Jakarta Bold at about -0.05em tracking; Edits only ships ExtraBold. Caption size is px at 1080, and 68 gives the reference's 37px x-height. Edits has no shadow emphasis, so a 25% black outline stands in for the soft halo.
- Sentence case as spoken, no punctuation (strip "GitHub," to "GitHub"), one line, hard cuts.
- `editCaption` resets font and size to IGSans 84: re-apply font, size and emphasis after every text edit.
- Re-running `generateCaptions` after a cut change adds full-length HelveticaNeue duplicates over the styled phrases: delete those.

**Cards and pills** (`scripts/lvhacks.py spec.json` renders every piece here, title and end card included: full 1080x1920 HEVC-alpha movies, `addOverlay` x 0.5, y 0.5, scale 1)
- Pick card ("GIFT 01" in the reference): white, 638x248 at 1080, radius about 18, faint soft shadow; logo (Simple Icons) or thumbnail on a light-grey rounded tile at left; small green mono eyebrow, bold Plus Jakarta title with tight tracking, grey mono chips.
  The eyebrow is a word ("MY PICK"), never a number: he rejected number tags on the concepts reel. Centre y 0.70 in the reference, 0.745 on his framing.
- Pills: white with black bold text, one per spoken item about 0.05s before its word; the row fades out over 3 frames.
- Entrance for cards, pills, tags and callouts: blur-in from about 0.88 scale and 16px low, sharp by frame 5 (0.17s), ease-out. Cards hold while their item is discussed and cut out hard.

**Hook title** (`kind: "title"`, overlay from 0 until the first section header cuts in)
- Line 1: his serif, pixelated. The exact font hides under the pixels; Instrument Serif drawn at 1/3.75 size with a 1px stroke, blown up nearest-neighbour and squeezed to 0.88, reads the same. Cap height 127px at 1080, baseline y 0.201, centred.
- Line 2: yellow #FCE400 script, Yesteryear (matches his looped G, slant and normal e; Yellowtail turns e and r into "ɛ" and "ɾ"). Sized so his "Gifting Guide" would be 193px tall, top at y 0.20, centred at x 0.6 under the serif's right half, shrunk only to fit 90% of the width.
- A line icon above (box 124px at 1080, centre y 0.112) draws itself from 0.13s over 0.6s; four sparkles twinkle around the lines; snow falls over the frame. Snow is his holiday touch: keep it for December reels and pass `"snow": false` on the title and end card otherwise.
- Text from his real hook title: "4 AI Concepts" / "before you graduate" on the concepts reel.

**End CTA** (`kind: "endcard"`, overlay from 0.2s after the last section's header cuts out, to the end)
- He shows it from the start of the CTA sentence, not on the word "comment".
- Viewfinder brackets (white, 3px, 69px arms, corners at x 0.043/0.957 and y 0.079/0.78) and snow appear first; 3 frames later a card wipes open from its left edge to full width in 8 frames, its text fading in from the third.
- Card: #F8F8F4, 780x186 at 1080 from (150, 190), radius 6, no shadow. Mono eyebrow ("WANT THE RESOURCES?", tracked 0.12em, #1B1F2A) and a green dot + "LIVE" at the top right; "Comment" in Newsreader (opsz 72, 400) with the keyword in Newsreader Italic green #26705B, 60px caps.
- The keyword is the one he says in his CTA ("links" on the concepts reel).

**In the reference, not built yet** (offer when a reel calls for one; frames in `ref/full`)
- Price tag: white tag with a punched hole and string, bold price, mono subtitle.
- Callout: white pill with a leader line drawing to a dot on the product in his hand.
- Check pills ("✓ Tutorials") that pile up one per item.
- One full-screen "field notes" explainer on grid paper for a concept.
- Palette for anything new: white cards, near-black text #1a1d29, green accent #1f7a5a, a mono like JetBrains or Geist Mono.

## Safe zones, Modern Bold captions and the CTA card (@robertmckeaveney, PIL-335, 2026-12-15)

Lucas asked for this creator's layout lesson, his exact caption look and his ending on every talking reel.
Source: instagram.com/reel/Dg6x99WzwX5 (4.1M views); the frame-by-frame study is `docs/references/script-study/formats.md` in the Pilot repo, media in `~/Movies/reels/script-study/refs`.

**Safe zones** (percent of the 9:16 frame, from his own overlays)
- Eyes on the top-third line, y about 34%; a 1.2x crop that drops them to ~21% is his "don't".
- Captions centred at y 54.6% (band 51% to 58%), just under the chin; captions low at ~79% are his "don't".
- Images go in one of two boxes: above the head (y 12% to 22%, x 27% to 73%) or on the chest (y 60% to 77%, same x).
- Exception: "Default reel style" screen cards may run x 5% to 95%; keep the text he needs to read inside the margins.
- Nothing in the outer frame: top 11%, bottom 17%, left 14%, right 14%, and never anything in the right column from y 47% down (Instagram's buttons).
- Place by his face first, as with every style here: these numbers assume a framing like the reference.

**Modern Bold captions** (Lucas's name; in Edits the font is `InstagramSansCondensed-Bold`, display name "Modern Bold")
- `generateCaptions`, preset `Word Highlight`, then `splitCaption` into 3-word phrases with the spoken word in yellow (Lucas, 2026-12-31; it was one word at a time). Setup in "Default reel style".
- Per caption: `setTextFont("InstagramSansCondensed-Bold")`, size about 65 (his glyphs are ~3.4% of frame height; confirm with `captureFrame` on the first reel and record the real number here), `setTextPosition(0.5, 0.546)` adjusted to sit just under the chin.
- White with a thin black outline standing in for his soft shadow; all lowercase, no punctuation.
- Red (255, 0, 6) only to mark a "wrong" example in a never/instead reel; yellow only on the word being spoken.
- `editCaption` resets font and size, so re-apply after every text edit.

**CTA card + shutter** (the ending of every talking reel)
- A card hard-cuts in on the CTA's key word ("follow" in his reels, "comment" in ours) and holds to the end, about 2s; no slide, scale or fade.
- His card is a dark-mode screenshot of his own profile header on a near-black rounded card (10, 14, 20), x 15% to 85%, y 4.5% to 22% (the top image box), and he points up at it.
- For @lvhacks use the "Comment <word>" end card (`lvhacks.py` endcard) when there is something to send, else a profile card; ask Lucas for a dark-mode screenshot of his @lvhacks header (never capture it through his logged-in account).
- Sound: `~/reels/audio/Shutter` lands one frame after the card's first frame (25 ms in his reel), at speech level, not louder.
- He also clicks the same shutter on every overlay that pops in mid-shot (none on overlays that arrive on a cut); offer that per reel, it is not the default.

**The never/instead format** he teaches with: each mistake and its fix drawn on screen the moment it is named (red for never, green for instead), then one line naming the whole template with every overlay at once, then the CTA card.

## His own look, not a copy (@gazisj personality reference, PIL-335, 2026-12-15)

Lucas: "we also want to be personalized and unique and our own niche and intersections so not just copying". @gazisj (Gazi Jarin, 793K) is the reference for what a recognizable voice and editing style look like; full study in the Pilot repo, `docs/references/script-study/creators-gazisj.md`.

- One visual signature of his own, taken from his real spaces and Pilot's look (purple, the app on screen), kept the same across reels; never her blue-purple room, fonts or yellow accents.
- Pace follows the content: fast cuts with short lowercase on-screen asides for a montage, long uncut holds when he riffs.
- Every build reel gets a second cut, a POV version under 15 s (her cyborg-eye short got 2.6M views against 841K for the full build).
- On-screen asides are their own layer: they react to what he says rather than repeat it (the script's "On screen" lines).

## Take choice: his look

- He rejects takes where he slouches on his arm, tilts his head, squints or has eyes half closed, even when the delivery is the loudest. Prefer upright, facing camera, open hands. Compare takes on frames, not just audio energy.

## Timing (learned the hard way)

- Whisper word starts run up to 0.25s late. Key every label, pop, click and zoom step to the measured acoustic onset (loudness envelope: the rise after the gap or consonant closure before the word), then pop ~0.05s early. He re-timed the hook clicks himself when they were keyed to Whisper.
- Keep ~0.07s before the first word and after the last at every cut, then check every cut edge: silencedetect at -35 dB ends chunks while a trailing "s" (0.15-0.25s of fricative) is still sounding, and starts them after a soft "f"/"If" onset. He heard "projects", "files" and "If" clipped on the concepts reel. Measure 10 ms windows of the removed audio next to each edge against room tone taken from his pauses (not file-start silence): speech = 14 dB above it broadband or above 3.5 kHz. Extend the clip over it, rounded up to whole frames (`trim` with a negative delta). A breath before a word is not speech; leave it.
- The very first word needs about 0.2s of lead-in, or phone playback swallows it.

## Sound effects (`~/reels/audio`)

- Volume around **-20 dB** (`volume_db: -20`), which is what he picked himself.
- Use them on visual events only: Shutter on image flashes, Woosh/Riser into a hook montage, Typing/Click under screen recordings, Bing/Bounce on a reveal.

## Script and hook notes

- Retakes: he picks the best take, not the last. Show the options.
- The hook is the first spoken sentence (minolee.mp4's "8 reasons ur stuck under 10K views" checklist, Nov 2026). It names who it's about and what's happening ("a day in my life as an 18 year old trying to ace a midterm", not "as a student"). It puts the pain or what's at stake before any tip ("u edited for 5 hours and got 200 views. here's why.", not "here are 3 editing tips"). It uses words a 10-year-old gets. The creator's own proof of stakes: "it's 1:36 AM. i promise i'll wake up at 6 AM" got 1.7M views vs 33K for a no-stakes opener five days earlier (one creator's anecdote, not a rule).
- On-screen text adds what the voice doesn't say (the question, the stakes, a number); it never repeats the spoken line. He says "i only studied for 1 hour", so the screen says "can i still pass?". Applies to title hooks and labels, not captions.
- Lines like "let me let you in on a little something, okay?" were cut as filler.
- Title hook format (he types it in Edits): viewer-facing "why you should/shouldn't ..." with about 8 lowercase words, shown in a black rounded pill at the top. No bait the video doesn't deliver (e.g. "in the age of AI" when AI is never mentioned).
- On-screen text (hooks, captions): bold sans. A serif only as one small accent (his favourite reference's hook subtitle); he disliked the 7-tools reel's big yellow italic serif words. Hook background none, white or black. No kinetic typography (words flying or bouncing in), the look AI edits are known for (creator tip, Nov 2026).
- He records alternate endings. On his first reel, "follow along because I intend to find out" went unused, so offer it as an option.

## Export and audio

- 1080x1920, quality high, frame rate = source (30fps phone footage: exporting at 60 just duplicates frames).
- Loudness: `reel.py loudnorm` (-14 LUFS, -1 dBTP) on the export.
- Keep clip volumes at 0 dB in Edits; the loudness pass does the boost. On the concepts reel the voice was at +7 dB, so Edits limited the peaks and then loudnorm (asked for `linear=true`) silently fell back to dynamic mode: two squash stages, and he heard his voice sound "a touch different".
- His speech is spiky (peaks ~22 dB over loudness), so -14 LUFS needs ~9 dB of peak limiting whatever the chain. Measured against the clean voice: -14 LUFS scored 11.5 dB closeness (signal vs difference after best gain), -16 LUFS 15.2 dB. The target is the lever, not the tool.
- Before that, even out takes from different sessions: measure each line's loudness and `setSound volumeDb` any clip more than ~1.5 LU off the median.
- Export SDR even though iPhone footage is HDR (HLG / Dolby Vision): Instagram's HDR handling is inconsistent and the graphics are designed for SDR.
- Music on an explainer with dense labels: advised none (her reference had none); his call.
- Files sent through Messages are compressed to 720p; never review or post those.

## Multi-file footage (learned 2026-10-10, 7-clip Pilot promo)

- Each iPhone recording has its own HEVC parameter sets. Lossless joins break:
  - ffmpeg concat `-c copy` keeps only clip 1's, so clips 2+ decode as solid green.
  - An AVFoundation passthrough join keeps all of them, but CapCut glitched (colour-block corruption) where they switch, and QuickTime plays it sideways.
- So the only lossless deliverable is separate pieces, cut by `resequence.py` with `avconvert -p PresetPassthrough`, which keeps Dolby Vision, rotation and the metadata tracks (ffmpeg `-c copy` drops the Dolby Vision box).
- A single file needs a re-encode. Offer it only if he asks for one file, and say plainly that it re-encodes.
- HLG to SDR with avconvert: the H.264 presets tone-map, but `Preset3840x2160` caps at 30fps, so slowing a 60fps clip on it repeats frames; `Preset1920x1080` keeps 60fps (the HEVC and ProRes presets keep 60 but stay HLG). Measured on year-2026, 2026-12-28.
- iPhone landscape footage is stored as 2160x3840 plus a -90 rotation flag. `ffmpeg -vf scale=720:1280` squashes it, so always probe the displayed size.
- What he wanted from a resequence: raw takes in script order, every pause kept, original quality. Labelled previews, silence trimming and an unasked re-encode all got rejected.
- Long renders: say the expected time up front and give a progress line; he interrupts silent multi-minute commands.

## Edits facts (metapilot-native, smoke-tested 2026-11-08)
- Edits can drop back to its home screen mid-session (three times on 2026-12-14, once right after `addOverlay`); every editor tool then answers "Unknown tool". `openProject` by id brings back the autosaved work, so `saveProject` after each batch of edits and re-check with `elements`.

- Sandbox: imports from the scratchpad, `~/reels` and `~/Downloads` all fail with "Sandbox bookmark unavailable". `~/Movies` works for import and export.
- Coordinates: x/y are the element centre, 0-1 from the top-left, +y down. Overlay `scale` is a fraction of canvas width. Clip zoom `scale` 1.0 = fit.
- Cut: `addMedia(path, audioKind: "")` lands on the magnetic main track at the playhead (at 0 in a new project). On IMG_3831-3853 a second file landed in front of the first because the playhead was still at 0, so `seek` to the timeline end before each `addMedia` to append. `splitAt(id, times)` returns every piece's id and span. `selectById` + `delete` ripples the gap closed.
- `splitAt` with `snap: "sourceFrameCeil"` can land up to two frames after the time asked (iPhone frame timing): ask a frame early on in-points, or `trim` left by -0.0333 after.
- An SDR (bt709) clip in a project of iPhone HDR footage exports about 2.7 levels low in green and 1.2 in blue (measured on a beige card, IMG_3831-3853). Where the colour must match exactly, pre-cancel it: `scale=in_color_matrix=bt709:in_range=tv:out_color_matrix=bt709:out_range=pc,format=gbrp,lutrgb=r='clipval+1':g='clipval+3':b='clipval+1',scale=in_color_matrix=bt709:in_range=pc:out_color_matrix=bt709:out_range=tv,format=yuv420p`. Without the explicit matrices ffmpeg converts with bt601 and shifts red by about 7.
- Static zoom: `setTransform(id, scale, keyframes: "reject", allowBeyondCanvas: false)`.
- Keyframed zoom: `setTransformKeyframes(id, keyframes)`, a JSON string of `[{"time", "x", "y", "scale"}]` with clip-relative times. Every keyframe needs all four, so pass `x 0.5, y 0.5`.
- Images: `addOverlay(path, startSeconds, x, y, scale)` lands 3s long; shorten with `trim(id, "right", 3 - wanted)`.
- B-roll (tested on IMG_3784): `addOverlay` the clip at `scale 1.0, x 0.5, y 0.5` (it lands full length, on its own track), `trim` right to the shot length FIRST, then `slipClip(id, +srcStart)`, then `setVolume(id, 0)`. Slipping before trimming fails: there is no source past the out point. 4K rotated phone clips fill 9:16 exactly.
- SFX: `addMedia(path, audioKind: "soundEffect")` lands at 0, then `move(id, toSeconds)` and `setSound(id, volumeDb: -20, reduceNoise: 0, enhanceVoice: 0)`.
- `setVolume` is linear gain (0.1 = -20 dB); `setSound` takes dB.
- Find ids by time with `elements(rangeStart, rangeEnd)` instead of tracking them.
- `captureFrame(times: "1.0,2.5", maxWidth: 360)` renders composition frames inline; use it to check placement before he watches.
- Export is HEVC-only. `setExportSettings` needs the full row: `resolution "1080x1920"`, `resolutionType "HD"`, `aspectRatio "nineBySixteen"`, `quality "high"`, `dynamicRange "SDR"`, `frameRate`.
  The file still comes out at the **project** frame rate, so `setFrameRate` on the project too. Then `export(path)` and poll `exportStatus`.
  Settings are per project: after any `openProject`, set the full row again before exporting. Skipping it gave 2312x6260-style files with the overlay letterboxed (2026-12-08).
- `loudnorm` works on the HEVC export (video copied).
- `hyperframes` is pinned to 0.8.96 because 0.8.106 404s on npm.
- After any main-track edit, re-read overlay and sound-effect positions with `elements`: `trim` rippled them along with the clips, while after a `delete` I set them by hand. Always finish with absolute `move`s and a check. Edits captions ripple too.
- Caption quirks: `trim` on a caption can report and set a wrong end (check `elements` after), `editCaption` refuses a higher word count, and moving or re-texting a caption redistributes its per-word timings unpredictably. To retime captions after swapping a take, regenerating beats hand-nudging.
- Style captions like her reference: preset `Short Hard Cut 1` (white, one word at a time), size 68, `y 0.74`.
- Whisper smears word timings over silence, and across joins when chunks are glued together, so `analyze` transcribes each speech chunk separately.
- `npx hyperframes transcribe X` writes `transcript.json` into the current directory, so run it from `$W/review/` or it overwrites `analyze`'s source-time transcript.
- Transitions: `addTransition(fromId, toId, filterId, durationSeconds)`; `dryRun: true` errors, so leave it out. The timeline length doesn't change. Overlays render on top of the transition, so end them where it starts.
- AI voiceover (TWD data reel, 2026-12-26): `addText` then `applyTextToSpeech(id, voice)` attaches the voice to that text clip (no separate element, no file on disk; identical text reuses its cached audio). `setTextVisibility(id, false)` hides the words and keeps the voice (`audioAudible: true`). Voices are Apple TTS: `alex` reads like a plain narrator (~150 Hz, a 12-word line in 4.7 s); `monster` is alex pitched down (~97 Hz), a novelty sound; `bold`, `proud`, `chill` are slower and higher. Measure timing by exporting each line in its own slot and reading onsets off the audio, then cut image states to the spoken word.
- Adding main-track clips pushed existing text clips down the timeline by the added length, and `trim` on a text clip stretched it instead of shortening it. Build the main track first, then `addText(atSeconds, duration)` each text at its final time and length; never trim or move a text after.
- Motion-graphics reels (charts, word-by-word text, wipes; TWD reel v2, 2026-12-26): render the picture as ONE silent video outside Edits (headless Chrome keyframes composited with PIL and piped into ffmpeg, as in `~/Movies/reels/twd-worst-episodes/v2.py`), then put it on the main track and add only the hidden TTS text clips. A single main clip means nothing ripples, and every visual event can be timed to the measured speech. Time events from measured TTS spans and comma gaps (silencedetect), not whisper word starts, which smear across silences.
- `alex` runs "Rate it on" together into "rated on". Two clips, "Rate it... on" then "Pilot." about 0.45 s later, gives a beat after "it" and whisper hears "rate it on pilot".
- Image clips appended with `addMedia` land at the end in order, 3 s each; `trim` snaps durations to the project frame rate, so place anything synced to them from the starts `trim` returns, not the plan.
- Zooming on a subject at the frame edge: the scaled clip must still cover the canvas, so anchor that edge (right edge: `x = 0.5 - (scale - 1) / 2`) rather than centring.

## Skit promos (jarvis-workshop, Nov 2026)

- Club workshop promos are multi-person skits shot as one file per scene, with retakes in separate files.
- Setups differed by up to 19 LU (far-mic seated scene vs close walk-up), so measure every kept piece and `setSound` it to the middle scene before review.
- His reference (`~/Movies/reels/IMG_3325-3331/ref/ref.mp4`, a Claude Builder Club MCP reel) whips between shots and ends on the event poster. He disliked `transition_quick_pan` (a blur with a zoomed smear) into the closing line and took a hard cut, which is what the reference does at that beat too. Don't fake whips digitally; offer the in-camera swing or a hard cut.
- The reference puts a square Claude tile (#D97757, white spark) over the head of whoever plays the AI. Track it with `detectSubjects` (face): it covers hair to chin at about 1.8x the face box width, centred at face centre minus 0.035 in y. The detector misses a head entering the frame, so keyframe those frames by hand.
- A skit file with no script lines can still be a scene. I dropped 3325 (her silently watching Iron Man's Jarvis on a laptop) as warm-up, and it was meant to be the opener. Sheet every file's frames before dropping it, and ask about silent stretches.
- Adding a shot to the front: `addMedia` inserts at the playhead (it appended here only because the playhead sat at the end). `splitAt` + `delete` it down, then `reorderClip(id, 0)`; captions, overlays (keyframes included) and SFX all shift with the main track.
- Captions for these (he asked for them, Nov 2026): `generateCaptions(source: "video")`, then preset `Default`, which is Instagram's own font (IGUIBetav9-Heavy, white with a dark edge). Set size 52 and `y 0.56` on every caption. Keep one phrase of 4-8 words per caption: split long ones at a clause, never split a product name ("Google | Calendar"), and fix mishearings with `editCaption` at the same word count.

## Voiceover over B-roll from audio-only takes (IMG_3784 Romeo-style reel, Nov 2026)

- His reference: Romeo Hazel's Sharespot TikTok, `~/Movies/reels/IMG_3784/ref/ref.mp4` (no music, 9 shots, phrase captions). Plan and picks in `~/Movies/reels/IMG_3784/plan.json`.
- Audio-only takes (.m4a) can't be cut on the main track directly: wrap each in black video with the audio copied (`ffmpeg -f lavfi -i color=c=black:s=1080x1920:r=30 -i take.m4a -t <dur> -map 0:v -map 1:a -c:v h264_videotoolbox -b:v 300k -c:a copy takeNNv.mov`), `addMedia` them, then `splitAt` (snap `sourceFrameCeil`) + delete as usual. B-roll covers the black.
- Picking between near-identical takes: measure per line (pace, loudness, pitch range in semitones, longest internal gap) and switch takes only at sentence breaks; one switch point sounds seamless when the takes are within ~1 dB.
- Key shot cuts to Edits' caption word times, not Whisper: Whisper put "and" 0.3s early and "pilot" 0.3s late on this reel. Generate captions first, then cut.
- `generateCaptions` makes a 1-2 frame duplicate-word caption at a main-track join; delete it.
- `splitCaption(id, t)` only succeeds when `t` falls between the start of the last word kept left and the start of the first word moved right (else "no tokens on one side"); both halves get NEW ids. `mergeCaptions(id, "right")` joins with the next. `editCaption` to lowercase keeps word counts.
- Romeo's caption look in Edits: `setCaptionStyle("Simple")`, then per caption `setTextFont("DMSans18pt-SemiBold")`, `setTextStyle(size: 60)`, `setTextPosition(0.5, 0.70)`. Lowercase, 1-4 word phrases; Simple pages a long closing line into two.
- `SendUserFile` caps at 30 MiB: send a 6 Mb/s h264 preview, keep the loudnormed `-final.mp4` for posting.

## Default reel style: screen cards over face or B-roll (@swerikcodes, Lucas 2026-12-31)

The default for every reel that explains an app, a tool, a build or a list.
One creator, one system, three modes; pick the mode at the Format topic.

| Mode | Use it when | Reference (instagram.com/reel/...) | Face on camera |
|---|---|---|---|
| Voiceover | the footage is him working, no talking take | DPHjpRMEdcI (35.5 s, app story), DQNam4xEWSI (24.7 s, "3 YouTubers", 12.5k likes) | one 2.8 s selfie beat, or none |
| Talking head | he filmed a take; this is THE talking-head reference | DQ4he8kkRMe (81 s, job-application agent) | about 70% |
| Mix | his own story plus an opinion | DQuDWb3EXoA (69.6 s, "am I using AI too much?") | about 78%, with B-roll bursts |

Videos, transcripts and contact sheets: `~/Movies/reels/references/swerikcodes/`.

**What Lucas chose for his version** (2026-12-31)
- Structure, cuts, pacing and screen cards: @swerikcodes.
- Captions: Lucas's Modern Bold, in 3-word phrases, with the spoken word in yellow.
- On @lvhacks reels, the title, section headers, end card and the drawings, animations and characters come from the @allenvert section above. Screen cards stay plain.
- Big title lines: yes, one or two per reel, hard cut in and out, never typed on.
- Built in Edits. Only the @allenvert drawings are rendered outside (`scripts/lvhacks.py`), then added as overlays.

### Rules all three modes share

- **Two layers.** The bottom layer is him (talking, or doing the work). The top layer is a screen card that proves the word being said. The voice never breaks.
- **Real screens only:** the App Store page, its reviews, texts from users, the alert email, the code, the chart. Prefer recordings that scroll or move the cursor, so a held card still moves.
- **Plain cards:** square corners, upright, hard cut in and out, no border, no animation.
- **Timing:** a card lands on its noun or up to 0.2 s before it. A still holds 0.8-2.7 s; a scrolling recording can hold up to about 5 s, or swap to the next recording in the same spot.
- **Let a card run across a cut underneath.** The base shot changes while the card stays put, so the cut feels smooth without a transition.
- **Go bare for opinions.** Cards show facts and steps. Admissions, warnings and the takeaway are his face with nothing on it.
- **Pace:** 210-275 words a minute, no gap over about 0.2 s, except one 0.5 s pause before the surprising line in the mix reel ("this is what really surprised me").
- **Sound:** about -14 LUFS. No clear music bed or card clicks showed in the audio analysis (waveform and spectrum, not a listen). The one obvious effect is a bleep on a swear.
- **Big title line:** only on the reel's key sentence, about 1.5 s, captions off while it shows.

### Mode 1: voiceover

- Story lines get a new shot every 1.1-2.3 s, and the shot acts out the line: head in hands on "humbling", looking up at towers on "took months", shutting the laptop on "crashes every single day".
- Once cards carry the picture, hold the same base shot (11 s and 5.6 s in the app reel). Don't burn B-roll under a card.
- Shots are a phone propped on the desk: wide, face in the upper middle, empty table in the lower third. Leave in his hand setting the phone down, or a whip pan: it covers a cut and stays raw.
- One live-sound beat early: a selfie line ("are the servers down again?") that whips to the laptop with the real alert, in one take. Offer it when the footage exists; never script the reaction for him.
- "It keeps happening" pile-up: small cards stack about 0.4 s apart ("the app is down again" texts), then one big card replaces them.
- List reels repeat one pattern per item: B-roll alone for 0.2-1.1 s on "first / now / finally", the profile card on the name, then one or two cards on the exact thing he recommends. Name one specific use per item, never only praise.
- One hard punch-in on the hook's key word (about 1.25x for 0.5 s, straight back). Once per reel, 4K footage only.
- The last second or so drops the card and returns to him working, on the CTA.

### Mode 2: talking head

- **Order:** the viewer's problem (0-3.8 s), the promise with the big title (5-7.8 s), then the whole result in 8.5 s as fast cards (code, job list, filter, the email it sends), and only then how it was built. The finished thing comes before the how-to.
- **Change the setup, not the zoom.** Three talking setups in the same room, swapped at topic changes (7.8, 19.1, 31.1, 42.9 s). Ask Lucas to film the script from 2-3 angles; with one angle, fall back to "Zooms" above.
- **How-it-works steps go to voiceover:** four desk B-roll blocks of 4.2-9.3 s, two with cards on top, each starting on a sentence break. About 30% of the reel.
- Over his face, a card starts just under the eyes, so he is still looking at the viewer while the screen shows.
- The last 12 s (the opinion and the CTA) is his face with no cards.

### Mode 3: voiceover and talking head mixed

- **Open on face for 1.6 s, then burst:** three proof shots in 6.5 s, one per credential (the badge and coffee on "software engineer", the booth on "startup", the revenue chart on "$1,000"). Then back to his face for the real question.
- After the burst, B-roll is a short 2-3.6 s breath every 6-15 s, never a long block. That is the difference from mode 2.
- **Cut mid-sentence both ways:** out to B-roll on the noun or verb it shows ("plan, code, debug"), back to his face on the last word of the phrase ("ship", "scratch").
- Numbers get the real chart on the number. A wide chart fills the width and pans sideways.
- He counts points on his fingers instead of using on-screen numbers. Keep takes where Lucas does that.
- The end card is the thing the CTA names, over his face.
- Matthew Shen's series parts (below) go half and half; use those numbers for "Day X" parts, these for everything else.

### Doing it in Edits

Not yet built end to end in Edits: check each new move with `captureFrame` on the first reel and correct the numbers here.

- **Base track:** voiceover wraps its audio as in "Voiceover over B-roll from audio-only takes"; talking head and mix use the take itself. B-roll goes on as a muted full-frame overlay, so the voice stays on the main track and never needs re-syncing.
- **Cards:** crop the screen recording to shape before import (`ffmpeg -vf crop=...`), then `addOverlay`, `trim` right, `slipClip`, `setVolume 0`. Add cards after the B-roll and check they sit above it.

| Card | Crop | `scale` | `x`, `y` |
|---|---|---|---|
| Desktop, voiceover | about 1:1 | 0.90 | 0.5, 0.40 |
| Desktop, over his face | about 4:3 | 0.90 | 0.5, 0.50 |
| Phone, voiceover | about 2:3 | 0.60 | 0.5, 0.37 |

- **Pan a wide chart:** `setTransformKeyframes` moving only `x`.
- **Captions:** `generateCaptions`, `setCaptionStyle("Word Highlight")`, `splitCaption` into 3-word phrases, then `setTextFont("InstagramSansCondensed-Bold")`, lowercase, white, spoken word yellow (#F8FF00). Setting that highlight colour is untested. If the style won't take the font or colour, tell Lucas; don't swap in another look quietly.
- **Caption height:** one height for the whole reel. Under the cards at `y` 0.70 by default; above his head at `y` 0.22 when the take has headroom. Never let a card cover them.
- **Big title:** `addText` with no animation, and delete the captions it replaces.

### Not from him

Tilted or blurred teaser cards, cards that swing or scale in, typed-on titles, all-caps captions.

### Ask for before cutting

The take or voice track, 5-8 desk clips from 2 places (typing, thinking, frustrated, closing the laptop, outside), and one screen recording per noun in the script. List what's missing by script line.

## Cluely-style skits (IMG_3815-3840 meeting skit, Dec 2026)

- Rubric and measurements: `~/Movies/reels/IMG_3815-3840/cluely-rubric.md`. Their grammar: POV line held over the cold open, every line captioned (one line, 2-5 words, lowercase except names and "I", keeps ?/!), no music, cuts every ~2.5s, reaction inserts 0.5-1s, ends on the punchline.
- Captions and POV are rendered, not Edits captions: `textlayer.py text.json out.mov` makes one HEVC-alpha overlay added at 0, full frame (`TL_SCALE=2` renders it for a 4K export).
  Exact Cluely spec, fitted glyph by glyph on Ep 10 (Lucas asked for pixel-exact, 2026-12-10): everything is Proxima Nova (TikTok's Classic font; on this Mac in iMovie's `Proxima Nova.ttc`).
  At 1080x1920: captions Medium 68px, baseline y=1468, ~3px dark edge, wrap past 855px with wrapped lines centred including their trailing space; POV Medium 72.5px, two lines on baselines 946/1014, centred mid-frame; name label Bold 112px + role Bold 66.5px (both lines Bold: Semibold read too thin to Lucas; stroke-width check: role stems 6px at 720 = Bold), left x=195, cap tops y=1158/1287, 0.2s fade-in at the start of the shot. Label shadow is a centred black glow, no offset: text mask spread 6px then blurred 12px, fully opaque at the letter edge (fitted to Roy's and Daniel's labels; Lucas rejected a faint 2px drop shadow twice).
  Split any caption that would wrap at a pause; Cluely almost always shows one line.
  Name + role labels go only on interview (confessional) shots, on each person's first interview, held for that whole segment; never on scene footage (Lucas, 2026-12-10).
  Reordering main clips leaves audio-lane pieces (detached lines, SFX, VO) where they were: re-`move` each to its shot afterwards.
- Edits re-reads a replaced file from disk, but `replaceElementMedia` refuses the same path: render each version to a new filename.
- `replaceElementMedia` resets the in-point to 0 and keeps the element length: on a split piece (one he cut out of a full-length overlay), `slipClip` it by its old `sourceInPoint`; on a longer new file, `trim` right with a negative delta.
  A shorter new file shrinks the clip and ripples every later clip, their texts AND the music's length (year-2026 v3); extend the clip before it by the same amount and they all ripple back.
- `addMedia` can land a plate one frame short or exact, unpredictably (app-builders, 2026-12-29: a 32-frame plate came in at 31, padded 33s at 33, a padded 31 at 30). Render every plate one frame long, read the clip's `end - start` after each add, and `trimClip` right to the exact length: a positive delta shortens, a negative one extends.
- Edits caches media by path: a re-rendered plate needs a new filename even for `addMedia`, or the old file loads.
- Caption QA: `capcheck.py export.mp4 text.json` transcribes each caption's own window. Treat a mismatch on a short window as a lead, then confirm on a longer window before changing text.
- Whisper's in-context word times drifted up to 0.5s on this mixed-mic cut; place caption edges from the 20 ms envelope (`env.py`) and sliding 1.6s windows instead.
- A line said cleanly in a take where the speaker is off-frame can go under another take's picture when the face is turned away: cut the audio to a wav, `addMedia(audioKind: "soundEffect")`, `move` it so the onsets match, and `setVolume 0` on the picture clip.
- Mixed lav/off-mic footage spread 20 dB here; set each piece with `setSound` before review (cut loud ones rather than only boosting quiet ones).
- The team's own direction (heard in the takes) was The Office look with zooms on random things, but Lucas rejected v7's 14 pushes and punches: "too many zoom ins".
  Keep every shot at natural framing (scale 1.0); the one zoom he kept is a static close-up on a written insert (MARCH 2027 at 2.2). Ask before adding any other.
- He also rejected v7 for "interactions cut off/missing/not fully finished". Let every line, reply and reaction land before cutting:
  - Never cut inside a word or a laugh; run the edge audit (`audit.py`: level and transcript at every in/out) before export.
  - Keep exchanges whole (question, "are you guys even listening?", "huh? what?") rather than trimming to the punchline.
  - Reaction inserts show the whole move (feet going up and landing), and end before the next speaker's first word.
  - Don't cover the opening speaker with cutaways; he wanted the presenter's whole first take uncut.
  - Where a file ends on a cut-off sound (a laugh 0.15s in), end the shot before it.
- Clearing keyframes: `setTransform(id, scale 1, x 0.5, y 0.5, keyframes: "clear")`; `setTransformKeyframes("[]")` is rejected. Positions beyond 0-1 need `allowBeyondCanvas: true`.

## Series parts (@matthew.shen.real "Day X" series, Lucas 2026-12-31)

Lucas asked for his pacing, storytelling, rawness and talk/voiceover mixing, not his styling.
Study, contact sheets, transcripts and videos: `~/Movies/reels/references/mathew-shen/` (Day 5, Day 11, Day 15 and the TikTok origin).

- **Relatable first, above every rule below** (Lucas, 2026-12-31: "it must be RELATABLE. Relatable/mirror hooks go viral because people see themselves in the experience"): every part opens on a moment the viewer has lived or is living, so they think "that's me" before it's about him.
  The hook and the first B-roll show the shared experience (the late night, the empty first sale, the doubt), and the part pays it off with his own version; the `script` skill's "Relatable first, with mirror hooks" rule writes those lines.
- **Open on today, proof within 1 s:** the first line says what happened today and the picture proves it (a screen filmed on the phone, a time stamp, the thing itself), never a recap.
- **Cut every pause:** no gap between words over about 0.2 s (his parts max out at 0.13-0.18 s); jump cuts land on sentence breaks.
- **Essay parts switch face and voiceover about every 3 s:** talk blocks average 3.0 s, B-roll blocks 3.6 s, roughly half and half (Day 5: 15 switches in 52 s).
- **Inside a B-roll block, a new shot on every noun, 1.1-1.5 s each, matching the word literally** ("science research" over a research poster).
- **Face gets opinions, admissions and asks; B-roll gets facts, lists, backstory and proof.**
- **B-roll comes in mid-sentence on the noun it shows** and hands back to his face on the next judgment word.
- **Camera-roll clips count as B-roll** for a story beat, even from months earlier (Photos read-only method; people rules still apply).
- **End on one unbroken talking shot of 5-7 s:** the montage goes up front, the close is him, uncut.
- **When the story changes time, change how it's filmed:** today handheld, backstory seated (Day 11 switches at "Two weeks ago").
- **Rawness lives in the footage and the admissions, not loose talk:** keep one real-time beat per part (a pause on purpose, a countdown, room sound), film screens with the phone instead of screen-recording, keep whip pans.
  The talk stays tight, and admission lines are his own words, never written for him.
- **Series mechanics:** the part number leads the caption; each part rotates format under the same title (essay, milestone, day in the life); recap the goal out loud only on milestone parts; a part goes up when there's something to show, not every calendar day (6 numbers in 9 days).
- **Hold one thing back and reveal it on a milestone part with the CTA:** Day 11's reveal plus "comment the word" drew 122 comments against 20-22 on the other parts.
- **Each part ends** on a plain line of his, a "comment <word>" card when something real exists to send, or "see you for part N+1".
- **Pilot's series goal is 1,000 users** (Lucas, 2026-12-31: "for us the goal is 1k users"), in place of his revenue goal: each part says where the count stands, re-read with a read-only `select count(*) from profiles` before filming, never a remembered number (113 on 2026-12-31, +30 in the last 30 days).
- **Not from him:** his wording and catchphrases, the preachy motivational tone, a revenue goal, the prestige montage, and family footage.
