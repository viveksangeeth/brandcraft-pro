# Contributing to BrandCraft Pro

Thanks for helping make better posters for small businesses. You don't need to write code to contribute.

## Good ways to help

- **Festival guides**: respectful motifs, colours and greetings for a festival (Vishu, Eid, Christmas, Pongal, Diwali, Durga Puja…), and the clichés to avoid.
- **Industry cliché lists**: what tired poster tropes to avoid for bakeries, salons, clinics, gyms, textile shops, real estate…
- **New languages**: Tamil, Hindi, Kannada, Arabic or others. Suggest fonts that are free to use and note shaping gotchas.
- **Example posters**: add a folder under `examples/` with `poster.html` and the rendered `poster.png`. Load fonts with `<link rel="stylesheet" href="../fonts/fonts.css">`; add any new open-license font to `examples/fonts/` with its license. Use a fictional business.
- **Script improvements**: better QA overlays, batch rendering, contrast checks.
- **Bug reports**: a prompt plus what went wrong (wrong text, broken Malayalam, cropped logo…).

## How to send a change

1. Fork the repository and create a branch.
2. Make your change. For examples, render with:
   ```bash
   python3 skills/brandcraft-pro/scripts/render_poster.py examples/<name>/poster.html examples/<name>/poster.png 1080 1350
   ```
3. Keep `SKILL.md` short and direct: it's read by Claude on every run.
4. Open a pull request describing what changed and, for visual changes, attach a screenshot.

## Rules for examples

- Fictional businesses only. No real logos or trademarks you don't own.
- Fonts must be under an open license (for example SIL OFL), with the license file included.
- No stock photos unless the license allows redistribution.

## Code of conduct

Be kind and constructive. Disrespectful or harassing behaviour isn't welcome.
