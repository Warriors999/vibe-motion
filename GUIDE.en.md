# Vibe Motion · English field guide

[Home](README.md) · [中文提示词手册](PROMPTS.md) · [中文技术蓝图](vibe_motion.md)

This compact edition covers the working method and uses the same preset IDs as the Chinese handbook.

## From brief to export

1. **Intent.** Decide what the viewer should remember. Give each reference a role. One file might own the wording, another the grid, a third the pace. If a supplied frame is the opening frame, start from what is already visible.
2. **Timeline.** Define each shot’s initial state, trigger, action, response and end state. Count transitions once. Start the reading hold when the last word becomes clear.
3. **Rendering.** Use HTML/CSS for type, SVG for paths, Canvas for dense particles, Three.js for spatial scenes and shaders for continuous fields.
4. **Capture.** Drive export from frame / fps. Seed randomness by object ID, wait for fonts and compare a frame before and after seeking. Cache simulations that depend on earlier frames.
5. **Delivery.** Specify the output. Use an H.264 MP4 for playback or request an alpha-capable format such as ProRes 4444 for compositing. Check text, cuts, duration and audio in the actual export.

## Pick a style

| ID | Visual direction | Motion cue |
|---|---|---|
| S01 | Product editorial, graphite on off-white | Rotate to the working face, then reveal the headline |
| S02 | Swiss grid, warm paper, red accents | Slide words up through baseline masks |
| S03 | Instrument display, cyan on near-black | Sweep once and resolve into verified readings |
| S04 | Dark software interface, thin borders | Expand the panel from the click point |
| S05 | Neo-brutalist stickers, hard shadows | Let the shadow shrink on impact |
| S06 | Bauhaus geometry, primary shapes | Let a rolling circle trigger a hinged triangle |
| S07 | Generative light, translucent ribbons | Move highlights along a slowly twisting surface |
| S08 | Retro print or terminal | Offset two ink passes or reveal glyphs in steps |

## Direct movement with the 12 principles

| Principle | Direction to try |
|---|---|
| Squash and stretch | Compress a soft backing on impact. Keep the lettering rigid. |
| Anticipation | Pull back for four frames at 30 fps before launching. |
| Staging | Reduce background contrast while the result appears. |
| Straight ahead and pose to pose | Key the fan opening. Let smoke evolve continuously. |
| Follow through and overlap | The strap swings after the bag stops. |
| Slow in and slow out | Space positions closer together near rest. |
| Arcs | Rotate the lid around its hinge. |
| Secondary action | A courier smooths an envelope while handing it over. |
| Timing | Compare a quick six-frame glance with an eighteen-frame turn. |
| Exaggeration | Enlarge the highlight without changing chart proportions. |
| Solid drawing | Preserve thickness, weight and contact shadows through a turn. |
| Appeal | Check whether the silhouette remains distinctive at thumbnail size. |

For a fast reveal, try cubic-bezier(0.16, 1, 0.30, 1). For a steady camera move with soft starts and stops, try cubic-bezier(0.76, 0, 0.24, 1). Let a conveyor run linearly. Choose only the principles that serve the shot.

## Reusable prompt

```text
Create [storyboard / generation prompt / working project] for [audience].
The viewer should remember [one idea]. Use [duration, dimensions, fps].
Copy [exact text]. Preserve [reference features]. Change only [allowed details].
Use [style, palette, type and material]. Keep [reading area] clear.
For each shot give the frame interval, focal point, trigger, path, timing,
secondary response, camera, sound cue, transition and final readable state.
For code, expose copy, colors, timing and seeds as configuration.
Deliver [files]. Report what was tested and what still needs review.
```

For revisions, identify the failing frame range, preserve working elements, change one variable and replay the adjacent cuts. For loops, compare the last three frames with the first three and avoid duplicating the endpoint.
