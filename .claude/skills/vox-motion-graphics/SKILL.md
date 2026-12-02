---
name: vox-motion-graphics
description: >
  Produce a complete narrated motion-graphics explainer video end-to-end with
  Higgsfield MCP: trend/topic research, fact-checked script, a locked style
  key, animated clips, documentary voiceover, and one final assembled MP4.
  Two house styles: Vox-style Mixed Media collage (flat editorial, burned
  subtitles) and cinematic paper-diorama documentary (sepia newsprint worlds,
  censor-bar cutouts, letterpress props, fake-oner FPV energy). Use this
  skill whenever the user asks for a "Vox-style video", "motion graphics
  explainer", "animated explainer", "data-driven video", "cinematic paper /
  newspaper collage documentary", "make a video about X", "make a video
  about something trending/viral", a video "like the AI bubble reference",
  or just "run the vox pipeline" — even when no topic is given (the skill
  finds a trending topic itself). Also use it for faceless narrated
  shorts/YouTube videos on geopolitics, money, or power via Higgsfield.
---

# Vox-Style Motion Graphics Explainer (Higgsfield MCP)

Turn one request — a topic, or nothing at all — into a finished Vox-style
explainer video: bold editorial collage visuals, a documentary narrator, tight
fact-driven writing, one final MP4. The pipeline runs on the Higgsfield MCP
`video-explainer` workflow with the **Mixed Media** preset as the default look.

**The Vox look, in one line:** archival photo cutouts with paper edges drifting
over flat color fields and textured paper, halftone accents, hand-drawn circles
and underlines, abstract growing charts and maps, snappy camera pushes — a
motion-designed magazine spread, never a filmed scene.

**Two house styles** — pick per brief, each with its own reference file:

- **Mixed Media collage** (default; `references/vox-prompts.md`) — flat, bright,
  playful-editorial; no text in clips, subtitles burned at assembly. Best for
  data stories, "why X" explainers, shorts.
- **Paper-diorama documentary** (`references/diorama-doc.md`) — cinematic sepia
  newsprint dioramas, censor-bar cutout figures, one burnt-orange accent,
  letterpress text ON props, fake-oner FPV camera. Best for geopolitics,
  money, power, anything the user wants "cinematic" or high-energy. Its
  style key and reusable props are generated once per account and recorded
  in `references/assets.md`.

## Operating mode

The free phases run hands-off; spending credits needs one explicit approval.

- If the user gave a topic, angle, duration, or voice preference — honor it.
  Everything they didn't specify, decide yourself using the defaults below.
- Run the free phases (T, R, 2, 3) without stopping.
- **Approval gate:** before the first **paid** generation, post one plan
  message — topic + runner-up, angle, format (16:9 / 9:16), block count,
  voice, engine, the full script, the Sources list, and the estimated
  credits (use `get_cost: true` / `estimate_video_cost`). Then **stop and
  wait for the user to approve**. Proceed without waiting only if the user
  said so in this request (e.g. "don't ask, just make it").
- After approval, never stop mid-pipeline to ask a question you can answer
  with a default. Delivering loose clips instead of an assembled MP4 is a
  failure. If the real spend is heading past the estimate by more than
  ~20% (many re-rolls), pause and tell the user.

Deviation note: the underlying Higgsfield `video-explainer` workflow asks the
user to pick style and voice interactively. This skill pre-answers those
questions (Mixed Media preset, auto-picked documentary voice) and shows the
choices in the plan message instead. Only show the preset gallery / voice
picker if the user explicitly asks to choose.

## Channel rules (non-negotiable)

These keep the output original, honest and within YouTube policy:

- **No recognizable real people.** Never prompt for, or route engines to
  render, a recognizable likeness of a real person (politicians included).
  Real people appear only as anonymous silhouettes, mid-shot figures with
  censor bars, or generic archetypes. Names may be spoken in narration
  when factually relevant; they never go into video prompts.
- **Never work around moderation.** If a job fails moderation, change the
  idea (different metaphor, more abstract figure) — do not hunt for an
  engine or phrasing that lets the same content through.
- **Facts vs. opinion.** Narration states verified facts plainly and marks
  opinion or speculation as such ("critics argue…", "one estimate puts…").
  Nothing in the script may be invented.
- **Original work.** "Vox-style" means the editorial collage *aesthetic*
  only. Never use Vox's name, logo, branding, music or footage, and never
  copy another creator's script, structure beat-for-beat, or thumbnails.
- **AI disclosure.** These videos are AI-generated. Remind the user, at
  delivery, to tick YouTube's "altered or synthetic content" disclosure
  when the video depicts realistic-looking events, people or places.
- **Not mass-produced.** Vary topics, structure and visuals between videos;
  each one must carry real research and a distinct angle. Templated,
  repetitive uploads risk YouTube's inauthentic-content monetization rules
  (check the current policy wording before scaling up).

## Defaults

| Setting    | Default                                | Override when… |
|------------|----------------------------------------|----------------|
| Style      | Mixed Media preset, id `80e4dd7b-cd65-42d4-b191-b58d62558602` | user names another preset or supplies reference images |
| Aspect     | 16:9 landscape (YouTube long-form) — pass `aspect_ratio: "16:9"` explicitly on every clip; the style key alone does NOT set framing | user says Short / TikTok / Reels / vertical → 9:16 |
| Duration   | 16:9: 3 minutes → N = 18 blocks. 9:16: 1 minute → N = 6 blocks. (N = minutes × 6, each block = one 10s clip) | user gives a length (1–10 min) |
| Character  | Faceless (no mascot)                   | user asks for a host/mascot |
| Language   | English narration                      | user asks otherwise (prompts stay English regardless) |
| Voice      | Auto-pick a deep, measured documentary narrator from `list_voices` | user wants to choose → show the picker and wait |
| Subtitles  | ON, font `anton` (bold condensed — fits the editorial look). Costs 0.05 credit per voiced block — mention it in the plan message. | user says no subtitles |

## Story engine (what separates a banger from postcards)

A sequence of pretty, disconnected scenes reads as a museum slideshow. What
makes the reference-grade videos hit:

- **One through-line object.** A single physical metaphor travels through
  EVERY block and escalates (a burning fuse crossing all scenes, a balloon
  being pumped toward a needle). The viewer holds it the whole runtime; the
  finale pays it off. Design this object before writing any block.
- **A question hook, answered last.** Put the question ON a prop
  ("WHO PAYS?", "WHO BLINKS?") in block 1 or the finale; the narration
  withholds the answer until the kicker.
- **Fake-oner.** Write every clip as one continuous FPV camera move that
  begins and ends in full motion blur (dive, whip, flare, fall) — hard cuts
  between blocks then read as one unbroken shot. Parallel generation, no
  frame-matching needed.
- **An impact every ~3 seconds** (slam, stamp, shockwave, snap) and at least
  one speed ramp per block (slow-mo beat → whip). Alternate extreme macro
  and wide diorama; whiplash the scale (giant face → ant-sized figures →
  colossal prop).
- **One reveal shot** the whole video is remembered by (crowd arranged into
  a meaningful silhouette, a reveal only visible when the camera cranes up).

## Pipeline

| Phase | What happens | Tools |
|---|---|---|
| T Topic | use the given topic, or research what's trending and pick one | WebSearch / WebFetch |
| R Research | gather verified facts, numbers, names; keep a Sources list | WebSearch / WebFetch |
| 1 Style key | reuse the saved key from `references/assets.md`, or make one | `generate_image` (16:9) / `resolve_explainer_preset` (9:16, free) |
| 2 Script | N narration blocks, Vox formula, ~20–24 words each | reasoning (free) |
| 3 Block prompts | N labeled video prompts in the Vox visual language | reasoning (free) — templates in `references/vox-prompts.md` |
| 4 Clips | N × 10s clips, style key attached to every one | `generate_video` (`gemini_omni`) |
| 5 Voice | one narrator, N takes, same voice_id on every block | `list_voices` + `generate_audio` (`seed_audio`) |
| 6 Assemble | stitch clips + takes into one MP4, burn subtitles | `explainer_video` |

Read `references/vox-prompts.md` before Phase 1 — it holds the style
descriptor, the block-prompt template with worked examples, and the negative
list. Phases T, R, 2, 3 are free; 4 and 5 cost credits, and so does 1
unless a saved key or the free 9:16 preset is used.

**Job model:** every `generate_*` call submits an async job and returns a job
id. Poll with `job_status { jobId, sync: true }` where the server exposes it;
if not, check completion via the tool-result/notification stream or
`show_generations`. A completed job id is reused directly as a
`medias[].value` on later generations and as `video`/`audio` in Phase 6 —
you rarely need the raw URLs. Use `get_cost: true` on one `generate_video`
call before Phase 4 to estimate total spend for the plan message.

## Phase T — Topic

**Topic given** → use it, go to Phase R.

**No topic** → find one that's popular *right now*:

1. WebSearch 2–3 angles: `trending topics this week <current month year>`,
   `most searched questions this week`, plus one vertical the user cares
   about if known (tech, money, science, sports…).
2. A good Vox-able topic has: a **"why/how" question** at its core, at least
   one **surprising number or reversal**, strong **visual potential** (maps,
   charts, objects, archival imagery), and broad appeal. "Why X is suddenly
   everywhere", "The real reason X costs so much", "How X quietly changed Y"
   are the shape you want.
3. Avoid: breaking tragedies and active disasters, raw celebrity gossip with
   no data angle, anything you can't verify with two independent sources,
   and any angle that only works by exaggerating or misleading (clickbait
   the video can't pay off).
4. Pick the strongest candidate yourself and state it in the plan message
   (with one runner-up in case the user swaps).

## Phase R — Research

Never script from memory. WebSearch the chosen topic, fetch the 2–3 best
sources, and collect: the hook stat, 3–5 concrete facts/numbers/dates, the
counterintuitive turn, and who/what/where specifics that make blocks vivid.
Cross-check every number against a second source. Keep a short **Sources**
list and include it in the final delivery message. No fabricated quotes, no
invented numbers — a vague true line beats a specific false one.

## Phase 1 — Style key

**First check `references/assets.md`.** If it holds a key for this style and
aspect, reuse that id — consistent look across videos, zero cost.

**Default (16:9), no saved key:** the Mixed Media preset image is vertical,
so generate a landscape key with `generate_image`, model `nano_banana_pro`,
`aspect_ratio: "16:9"`, using the STYLE KEY prompt in
`references/vox-prompts.md`. Poll to completion; that job id becomes the
style key. (Costs one image generation — include it in the plan estimate.)
Afterwards, write the id and date into `references/assets.md` so later
videos reuse it.

**9:16 Short, no saved key:** call `resolve_explainer_preset` with preset id
`80e4dd7b-cd65-42d4-b191-b58d62558602` (Mixed Media). The returned
`media_id` IS the style key. This branch is free. If the preset id is
rejected, list presets with `get_presets` and pick Mixed Media there.

Attach the key as `medias: [{ value: <id>, role: "image" }]` on **every**
clip in Phase 4.

## Phase 2 — Script (Vox formula)

Write N blocks, labeled `Block 1 … Block N`, one per 10s clip. Each block is
**~20–24 words** (~8–9s spoken; hard ceiling ≈9.5s — a slight overrun gets
pitch-safe speed-up at assembly, a big one needs a shorter line). Plain
spoken text only: no stage directions, no parentheticals, numbers spelled
out ("seventy percent", "twenty twenty-four").

Structure the N blocks like a Vox piece:

- **Block 1 — cold open.** The most surprising fact or question, stated
  flat. No greeting, no "in this video".
- **Block 2 — stakes.** Why this is weird or why it matters to the viewer.
- **Middle blocks — evidence.** One idea per block, each anchored to a
  concrete number, date, place, or comparison from Phase R. Escalate.
- **Block N−1 — the turn.** The counterintuitive reveal, the "but here's
  the thing".
- **Block N — resolution + kicker.** Land the answer, end on a line that
  reframes the opening fact.

Tone: curious, precise, a little wry. Short declarative sentences. The
narrator explains, never hypes.

## Phase 3 — Block prompts

Write N video prompts, one per block, each visually translating its
narration line into the Vox collage language. Use the exact labeled template
and the scene vocabulary in `references/vox-prompts.md`. Two rules that are
easy to forget:

- **No readable text anywhere in the clips.** AI-generated lettering
  garbles; typography beats are expressed as abstract highlight bars,
  redaction blocks, circles and underlines instead. Real captions are burned
  server-side in Phase 6.
- **No one speaks on screen.** The `AUDIO:` line is ambient/SFX/music only;
  narration is added per block at assembly.

## Phase 4 — Clips

**Engine choice:**

- `gemini_omni` — 30 cr/clip, fast, workhorse for Mixed Media collage.
- `seedance_2_0` — 45 cr (720p std) / 90 cr (1080p), ref-grade cinematic:
  executes in-prompt cuts ("Shot 1 … Cut to shot 2"), real speed ramps and
  FPV moves, native SFX sound design (`generate_audio: true`) that survives
  under the voiceover. Default for the diorama style and any "make it
  impressive" brief; call template in `references/diorama-doc.md`.

Submit N `generate_video` jobs — style key on every single one (plus any
reusable prop assets as extra `image_references`):

```
generate_video
  model: "gemini_omni"
  prompt: <Block N video prompt>
  duration: 10
  resolution: "720p"
  medias: [ { value: "<style key media_id or job id>", role: "image" } ]
```

Pass `aspect_ratio` explicitly ("9:16" or "16:9") — despite what the base
workflow claims, the key image does not reliably set framing; a real run with
a 9:16 key still produced 16:9 clips. Also expect the server to intercept the
first submission with a `preset_recommendation` notice (it pattern-matches
collage prompts to its "3D RENDER" preset): decline it by resubmitting with
`declined_preset_id` from the notice's `retry_literal_with` — never accept a
photoreal/3D preset. Submit in batches, record every job id against its block
number, re-submit only failed blocks. If a clip renders photoreal/live-action, strengthen the STYLE and
NEGATIVE lines and re-run that block — two identical failures means the
prompt is wrong, not the seed. If `gemini_omni` is rejected, confirm the
current video model id with `models_explore(type: 'video')`; never silently
switch to a photoreal model.

## Phase 5 — Voiceover

1. Call `list_voices`. Auto-pick a **deep, measured, documentary** narrator
   (calm authority, not ad-read energy); note its exact `voice_id` and
   `voice_type`. Only show the picker and wait if the user asked to choose.
2. One `generate_audio` call per block, same voice every time:

```
generate_audio
  model: "seed_audio"
  voice_type: "<preset|element>"
  voice_id: "<from list_voices>"
  prompt: "<Block N line, plain text>"
```

Fitting knobs if a take runs long: `speech_rate` (-50..100) up a notch, or
shorten the line and re-voice. Record each take's job id against its block.

**Verify every take's real duration before assembling** — read `durationSec`
from the completed job (`show_generations`) and target **9.0–10.5s** per
take. The assembler centers short takes (a 7s take starts ~1.5s late — reads
as desync) and speed-compresses long ones (a 13s take gets squeezed 30% —
reads as rushed). TTS pacing is wildly unpredictable: narrator voices pause
~0.7s at every period, so choppy name-heavy lines read ~1.8 words/s while
one flowing comma-joined sentence reads ~2.5 words/s — the same word count
can differ by 4+ seconds. Prefer single flowing sentences, expect 1–2
re-voice rounds, keep the best take per block; a slight overrun beats a
late start.

## Phase 6 — Assemble (automatic, mandatory)

The moment all clips and takes are done, assemble — in the same run, without
being asked:

Before assembling, read the finished clips' actual `width`/`height` from
their job records and pass THOSE — if the clips rendered in a different
aspect than planned, the assembly must match the clips, not the plan.

```
explainer_video
  params:
    width: 1280           # 720 for 9:16 — always the clips' real size
    height: 720           # 1280 for 9:16
    subtitles: { font: "anton" }   # omit if user said subtitles off
    items:
      - { video: "<clip 1 job id>", audio: "<voice 1 job id>" }
      …
      - { video: "<clip N job id>", audio: "<voice N job id>" }
```

Blocks are fixed 10s windows: short takes are centered, slight overruns are
sped up pitch-safely, video is never stretched — total = N × 10s exact.
Poll the returned job to completion, then present the final MP4 with
`job_display`.

## Delivery

Final message: the video, the topic + angle in one sentence, the full script
(so the user can reuse it), the Sources list, the credits actually spent,
and a reminder to tick YouTube's altered/synthetic content disclosure where
it applies. Then offer — don't run unasked — `youtube-agent:yt-package`
(title + thumbnail), `youtube-agent:yt-seo` (description, tags) and
`youtube-agent:yt-chapters` if the video is headed to YouTube.

## Failure handling

- Clip drifts off-style → re-attach the key, tighten STYLE/NEGATIVE, rerun
  that block only.
- Voice take > ~9.5s → shorten the line or raise `speech_rate`, re-voice
  that block only.
- `voice_id`/`voice_type` errors → you skipped `list_voices`; call it and
  reuse one exact pair everywhere.
- Assembly rejects an id → the job isn't terminal yet; poll it, then retry
  assembly with all N items in order. Block N's audio always lands on clip N.
- Video job status `failed` or `nsfw` with no error text → moderation, not
  bad luck. Change the content, not the engine: remove names and
  recognizable faces from the prompt (anonymous mid-shot figures with
  censor bars instead), and replace flagged imagery such as "mushroom
  cloud" with a different metaphor. Never route a block to another engine
  just because it will render what the first one refused.
- User wants isolated deliverables (SFX-only track, single clips, stills):
  raw clips have no voice — narration exists only in the assembly, so
  extracting per-clip audio/frames locally (AVFoundation/ffmpeg) yields
  clean voiceless assets.
