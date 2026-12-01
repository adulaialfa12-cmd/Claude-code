# STYLE GUIDE — our stick-figure explainer look

Reference used for *style only*: a 2D stick-figure history cartoon (flat vector, sparse backgrounds, pale sky + sand, one saturated accent). We take the **technique** (flat colours, uniform line, sparse scenes, diagram cutaways). We do **not** copy its characters, scripts, titles, thumbnails, branding or game footage (the World of Warships UI near 1:58 is someone else's game footage; never reuse it, redraw any diagram ourselves).

The existing project style line in `images/prompts.json` already matches this. Keep using it as the base for every picture.

## 1. Style line (paste at the end of EVERY image prompt)

```
Hand-drawn 2D explainer cartoon, thick slightly wobbly black marker outlines, flat fills in muted earthy colors (sandy tan, warm brown, pale sky blue, soft orange), no gradients and no shading, round white-faced stick-figure people with simple dot eyes, light and friendly mood. Plain white background, no text, no labels, no numbers, no arrows, no shadows, no frame.
```

## 2. Colour palette (use these, nothing else)

| Role | Name | Hex |
|---|---|---|
| Sky | Pale sky blue | `#A5C9E3` |
| Ground | Sandy tan | `#D6C2A7` |
| Ground (light) | Parchment | `#E5D9C5` |
| Grass | Muted green | `#8BA37B` |
| Indoor wall | Warm taupe | `#B0A8A0` |
| Wood / tables / hide | Warm brown | `#7A5230` |
| Line work | Near-black | `#1A1A1A` |
| **Single accent** | Soft orange | `#E58A3A` |
| Alert (rare, one per scene max) | Deep red | `#B3261E` |

Rules: pastel earth tones for 90% of the frame; exactly one accent per scene; red only for the single thing the viewer must notice.

## 3. Characters

- Round white head, two dot eyes, simple curved brows, small nose; hair/beard in dark brown.
- Thin black stick arms and legs, one stroke weight everywhere, rounded line ends.
- One hide wrap or simple garment in tan; the hero keeps **one small red bead on a cord** (signature detail, keeps him recognisable).
- Pose, not facial detail, carries the emotion.

## 4. Scenes and composition

- 16:9, medium or wide side-profile shots.
- Horizon line: sky above, sand/grass below. Background is symbolic, not detailed.
- One idea per picture. Lots of empty space; nothing touching the edges.
- Diagrams: cutaway panels and split comparisons, drawn by us, labelled in the video layer (Remotion), never baked into the image.

## 5. Light and texture

Flat, shadowless, matte fills. No grain, gradients, glow or paper texture.

## 6. Text on screen (added in Remotion, not in the image)

Rounded sans-serif, near-black on white speech-bubble or plain text box, upper or lower third, pops in on the narrated word.

## 7. Motion

Hard cuts, gentle slides and pans, small eased moves. Muzzle-flash style bursts only for comic emphasis, simple yellow and orange vector shapes.

## 8. Prompt templates

**Character**
```
a round-headed stick-figure [role] with a plain white round face, two dot eyes, short messy dark-brown hair, thin black stick arms and legs, wearing a simple tan hide wrap and one small red bead on a cord around the neck, [pose], full body, front view. Lots of empty space around it, nothing touching the edges. <STYLE LINE>
```

**Object / prop**
```
a single [object], simple hand-drawn shape, thick wobbly black outline, flat fill in [palette colour], centered, lots of empty space. <STYLE LINE>
```

**Scene**
```
wide side view of [setting] with pale sky-blue (#A5C9E3) above a sandy (#D6C2A7) horizon, a few simple shapes, [one stick-figure doing one action], one soft-orange (#E58A3A) accent. <STYLE LINE>
```

**Diagram cutaway**
```
clean cutaway of a [mechanism] on a warm-taupe (#B0A8A0) panel, flat fills, uniform black line art, no text or labels. <STYLE LINE>
```

## 9. Quality checklist before a picture ships

- [ ] No text, numbers or logos inside the picture
- [ ] Only palette colours, one accent
- [ ] Same line weight and face style as the hero
- [ ] Nothing cut off at the edges
- [ ] Not a copy of another creator's character or a game's UI
- [ ] Max 2 remakes, then simplify the prompt
