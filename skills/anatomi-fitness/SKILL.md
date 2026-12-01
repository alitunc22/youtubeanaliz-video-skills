---
name: anatomi-fitness
description: Make a narrated fitness explainer video with a gray anatomy figure on a blue-gray background. The target muscle group flashes red, and the video uses taped polaroid comparison cards (thin vs thick, wrong vs right), handwritten labels, an exercise list with sets x reps, and a count-up stat. Use for workout, muscle, posture or "why train X" videos in 16:9 or 9:16. Rendered locally with HyperFrames.
---

# anatomi-fitness

This skill turns a fitness topic into a short explainer. A gray anatomy figure stands on a blue-gray background, and the muscle being talked about flashes red. Before/after polaroid cards and a numbered exercise list follow. Everything runs on the user's computer.

**Read in this order:**
1. `references/STYLE.md`: identity, muscle groups, scene types.
2. `references/PRODUCTION.md`: scenario format and commands.
3. `references/QUALITY.md`: checks to run before delivery.
4. `references/KURULUM_TR.md`: setup, only if `doctor` fails.

## Workflow
1. **Brief.** Ask for the muscle or goal, the audience level, the length (default 30–45 s) and the format.
2. **Health facts.** Write only general, widely accepted exercise information. Don't promise "guaranteed results". Never give medical diagnosis or treatment advice. For pain, injury or illness, add one closing sentence: "a doctor or physiotherapist should decide".
3. **Scenario.** Use these scenes in this order:
   1. `baslik` hook
   2. `figur` (where the muscle is)
   3. `karsilastir` (the difference)
   4. `liste` (the moves)
   5. `sayac` or `baslik` close
4. **Produce.** Run `python scripts/doctor.py`, then `python scripts/uret.py senaryo.json --cikti videolar/<ad> --render --gif`.
5. **Check and deliver.** Run through `QUALITY.md`, then give the user the MP4 and GIF paths.

## Rules
- **Paid voice.** OpenRouter voice costs money, so use it only with the user's approval. Read the key only from the environment variable.
- **Figure.** The figure is always the plain gray anatomy figure. Never put a logo, letter, brand mask or a real person on it.
- **New muscle group.** Add it to the `kaslar()` function in `stil.py`, in the same 400×900 figure coordinates.
