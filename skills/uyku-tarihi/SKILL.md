---
name: uyku-tarihi
description: Make a slow, calm "history for sleep" video. A soft narrator tells a period story over dim, layered night scenes (village, castle, harbor, desert camp, old town, forest, candlelit room), with moonlight, candle glow, slow fades and a gentle camera drift; almost no on-screen text. Use for sleep history, bedtime documentaries, "uyku için tarih", long calm narration, in Turkish or other languages, 16:9 or 9:16. Rendered locally with HyperFrames.
---

# uyku-tarihi

Turns a historical topic into a calm bedtime video: "Close your eyes. Tonight we go to a small village in the Middle Ages…". Scenes are dark blue layered silhouettes lit by the moon, windows and candles. Lights come on slowly, the camera drifts, and text is kept to a minimum. Everything runs on the user's computer.

**Read in this order:**
1. `references/STYLE.md`: identity, settings, objects, scene types.
2. `references/PRODUCTION.md`: scenario format and commands.
3. `references/QUALITY.md`: checks to run before delivery.
4. `references/KURULUM_TR.md`: setup, only if `doctor` fails.

## Workflow
1. **Brief.** Get the period, place, topic, length (default 1–3 min for a sample, longer on request) and format. Do not ask again for anything the user already gave.
2. **Fact check.** Use only historical details you can verify. When unsure, keep the claim general ("in those years", "many households") and never invent numbers, names or dates.
3. **Scenario.**
   - Calm, second person, present tense, short sentences. No cliffhangers, no exclamation marks, no sudden turns.
   - Order: one `acilis`; then `manzara` and `yakin` scenes, changing the setting every 1–3 scenes; one `kapanis`.
   - Each scene is 2–3 sentences (8–20 s). Use `"hiz": 1.2`–`1.35` in `ses` for a slow voice.
4. **Check tools and produce.**
   - Run `python scripts/doctor.py`. If no voice engine is set up, offer `--ses yok` for a silent draft (set `sure` per scene).
   - Then run `python scripts/uret.py senaryo.json --cikti videolar/<ad> --render --gif`.
5. **Verify and deliver.** Go through `QUALITY.md`, then give the user the MP4 and GIF paths.

## Rules
- **Cost.** OpenRouter voice costs money. Use it only after the user agrees, and read the key only from the environment variable.
- **Calm.** No loud colors, no fast motion, no jokes or shocking details. Violent or tragic history is told gently and respectfully, or left out.
- **People.** Do not draw real people or famous faces. Scenes are landscapes and objects.
- **New elements.** Build any new setting or object in the same grammar and add it to `stil.py`:
  - flat silhouettes from the palette, no outlines;
  - light only from the moon, windows, candles or lanterns (`_isik`);
  - deterministic positions (no random numbers).
- **Originality.** Long, mass-produced narration can fall under YouTube's reused/repetitive content rules. Help the user add their own research and voice.
- **Reporting.** Never report a render or a test as passing unless it actually ran.
