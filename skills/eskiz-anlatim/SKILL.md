---
name: eskiz-anlatim
description: Make a narrated explainer video in a hand-drawn sketch style, where a pencil line draws each illustration on white paper, colored-pencil hatching fills it in, and hand-lettered capitals appear as they are spoken. Use for "eskiz video", "çizim anlatım", sketch or whiteboard-like explainers, survival tips, how-to and "what to do when..." topics, in 16:9 or 9:16. Rendered locally with HyperFrames.
---

# eskiz-anlatim

This skill turns a topic into a narrated sketch video. On white paper a pencil line draws one illustration at a time. Colored-pencil hatching then fills it in, and hand-lettered capitals come in word by word as the narration says them. Everything runs on the user's computer, and the default voice (Piper) is free.

**Read in this order:**
1. `references/STYLE.md`: visual identity and scene types. This file is binding.
2. `references/PRODUCTION.md`: scenario format and commands.
3. `references/QUALITY.md`: checks to run before delivery.
4. `references/KURULUM_TR.md`: setup, only if `doctor` fails.

## Workflow
1. **Brief.** Get the topic, language, length (default 30–45 s) and format (`16:9` or `9:16`) from the request. Do not ask again for anything the user already gave.
2. **Scenario.**
   - Write `senaryo.json` in the format from `PRODUCTION.md`.
   - Each scene is 1–2 short sentences in plain, direct second person.
   - Open with a strong hook line and close with a short takeaway.
   - Use only the scene types listed in `STYLE.md`.
3. **Check tools.** Run `python scripts/doctor.py`. If no voice engine is set up, offer `--ses yok` for a silent draft.
4. **Produce.** Run `python scripts/uret.py senaryo.json --cikti videolar/<ad> --render --gif`.
5. **Verify.** Work through `QUALITY.md`:
   - lint reports 0 errors;
   - snapshot stills of every scene look right;
   - no silence gap longer than 0.3 s.
6. **Deliver.** Give the user the MP4 path (`renders/video.mp4`) and the GIF path, plus the preview command `npx --yes hyperframes@0.8.173 preview`.

## Rules
- **Cost.** OpenRouter voice costs money. Use it only after the user agrees. The key is read only from `OPENROUTER_API_KEY` and never goes into a file.
- **Drawing.** For an icon that isn't in `IKON`, draw a new one in the same grammar and add it to `stil.py`:
  - 200×200 viewBox;
  - round line caps;
  - ink outline;
  - fill only from the palette.
- **Originality.** Never copy another creator's characters, logo, name or footage.
- **Reporting.** Never report a render or a test as passing unless it actually ran.
