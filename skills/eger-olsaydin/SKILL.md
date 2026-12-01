---
name: eger-olsaydin
description: Make a narrated "Eğer ... olsaydın?" ("What if you were...?") period story video. It is told in second person with flat, bold-outlined cartoon scenes (coffeehouse, room, train, street, village), round white-headed characters, a big year title card and a slow camera. Use for second-person history, nostalgia, "what if you lived in 1964..." style videos, in Turkish or other languages, 16:9 or 9:16. Rendered locally with HyperFrames.
---

# eger-olsaydin

Turns a historical or nostalgic topic into a second-person story video: "It's 1964. You're sitting in the coffeehouse…". The video opens on a big year card. Next come flat cartoon period scenes, and the ending is a question to the viewer. Everything runs on the user's computer.

**Read in this order:**
1. `references/STYLE.md`: identity, settings, characters, scene types.
2. `references/PRODUCTION.md`: scenario format and commands.
3. `references/QUALITY.md`: checks to run before delivery.
4. `references/KURULUM_TR.md`: setup, only if `doctor` fails.

## Workflow
1. **Brief.** Get the period, place, role (e.g. "a 1985 grocer"), length (default 30–60 s) and format.
2. **Fact check.** Use only historical details you can verify. When unsure, keep the claim general (e.g. "in those years") and do not make up numbers.
3. **Scenario.**
   - Write in second person, present tense, with short sentences.
   - Plan the scenes in this order:
     1. one `yil` card;
     2. 3–6 `sahne` / `yakin` scenes, changing the setting at each new beat;
     3. one `soru` close.
4. **Check tools and produce.**
   - Run `python scripts/doctor.py`.
   - Then run `python scripts/uret.py senaryo.json --cikti videolar/<ad> --render --gif`.
5. **Verify and deliver.** Go through `QUALITY.md`, then give the user the MP4 and GIF paths.

## Rules
- **Cost.** OpenRouter voice costs money. Use it only after the user agrees, and read the key only from the environment variable.
- **Characters.** Characters are always the round white head with dot eyes. Never draw a real person, a known character or a famous face.
- **Sensitive history.** Topics like migration, war or loss get a respectful tone. Skip jokes and blame.
- **New elements.** Build any new setting or prop in the same grammar and add it to `stil.py`:
  - 5 px dark outline;
  - flat fills from the palette;
  - no gradients.
