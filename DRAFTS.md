# Drafts — The Product Photo Prompt Formula

Gate: 1-780 characters. Brief: template + filled example, under 120 words.
Judge order: (1) is a reusable formula, (2) every photographic decision
locked as a slot — lighting, background, angle, lens, style — (3) new
product drops in with one/two word swaps, (4) example resolves into a
shootable scene, (5) plain/compact, paste-ready today.

## Draft 1 (in main.py)

Template locks PRODUCT / ANGLE / BACKGROUND / LIGHT / LENS / STYLE with a
concrete default in each slot, square frame + 80% fill fixed, soft contact
shadow, and an avoid list (props/hands/text/watermark/distortion) as the
negative prompt. Example reuses the exact sentence skeleton with the slots
resolved for a matte-black 350ml steel bottle, proving reuse is swap-only.

## Improvements to try in revision

- Give 1-2 alternates inside slots (flat-lay / straight-on; pastel / stone)
  so sellers see the swap without rewriting — if characters allow.
- "Swap only bracketed slots" instruction makes reusability explicit.
- Keep example word-for-word parallel to template so the judge sees the
  slots resolve; only product + label/logo should differ in kind.
- Watch total: alternates cost characters; trim filler ("of square frame"
  -> "square frame") before dropping a decision.
