---
name: interview-edit
description: Prepare a paper edit from timestamped interview transcripts, preserving speaker context, quotes and recording timecodes. Use for interviews and observational documentaries.
---

# Interview Edit

Read the question and the answer around every selected line. Keep source filename, speaker, original in and out, exact quote, intended sequence time and context notes. If word timing is unavailable, flag the range for listening. Never manufacture a precise quote boundary.

Assemble a complete thought, a change in perspective and a closing image. Preserve qualifiers, corrections and denials. Mark gaps and reordered material. Keep room tone under transitions and avoid reaction shots that imply an unsupported response.

Deliver an edit decision list, runtime calculation and captions. Keep source timecodes separate from the running edit clock. Check overlaps, speaker labels, consent or rights notes and redactions. Use only supplied or verified dialogue in the final edit.

## Hand off the edit

When the user wants a board, include a fenced plain-text block with one row per shot in this order.

```text
2 | Hold on the room before the answer | -
3 | Interview close-up, use verified audio | [Exact transcript excerpt]
```

Those lines illustrate the format. Replace them with the user's story. Start each row with its duration in seconds, followed by the visual direction and the spoken caption. Separate fields with a single vertical bar. Use a dash for silence. Keep sources, production notes and sound cues outside this block. Write the board and production notes in English. Time the read aloud if audio is available, otherwise label pacing as an estimate. Split long captions at a natural pause and check the total against the brief.
