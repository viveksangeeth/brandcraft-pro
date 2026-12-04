# BrandCraft Pro

**A Claude skill that designs premium, on-brand posters for real shops and businesses, in English and Malayalam.**

Offers, services, products, festival greetings (Onam, Vishu, Diwali, Eid, Christmas), announcements and hiring posts. Instead of one generic template, it works like an art director: it asks for the brief once, researches what strong brands in that industry do, writes 10 layout ideas, designs the 3 best, tests them on a phone-sized thumbnail, and then builds the full kit in every size you need.

<p align="center">
  <img src="examples/onam-cafe/poster.png" width="420" alt="Example: an Onam greeting poster for a fictional café, a filter coffee served on a banana leaf with ഓണാശംസകൾ set in Anek Malayalam">
  <br><sub>Example output: an Onam greeting for a fictional café. <a href="examples/onam-cafe/poster.html">Source HTML</a></sub>
</p>

## Why it's different

- **Exact text, every time.** Posters are built as HTML and rendered with Playwright, so prices, phone numbers, dates and your logo are pixel-exact. No AI-garbled lettering.
- **Malayalam done right.** Real Malayalam fonts (Anek Malayalam, Noto Sans Malayalam, Manjari) with correct conjuncts and chillu letters (ൻ ർ ൽ ൾ ൺ).
- **No clichés.** It lists the tired tropes of your industry (fake 3D gold text, starburst "SALE" badges, stock lamps and flower borders) and refuses to use them.
- **Tested before you see it.** A 1-second phone read at 25% and 12% size, safe margins for print, WhatsApp status and Instagram story crop zones, copy checked character by character.
- **Never invents facts.** No made-up discounts, prices, phone numbers or claims. Missing details become clear placeholders.
- **A full kit at the end.** Instagram post 1080×1350, square, story and WhatsApp status 1080×1920, print-ready A4/A3 PDF, and a wide banner if you ask.

## The 7-step workflow

1. **Brief**: one round of questions, only for what's missing.
2. **Research**: what the best brands in your industry and region do, and the clichés to avoid.
3. **Ten ideas**: ten distinct layouts, then the best three, with reasons.
4. **Three concepts**: fully designed and truly different, not colour swaps.
5. **Self-test**: phone read, print clarity, story crop, exact copy, logo fidelity, cliché check.
6. **You pick**: A / B / C side by side. Nothing else gets built until you choose.
7. **Full kit**: every size, laid out properly for each format, not just cropped.

## Install

### Claude Code (plugin)

```text
/plugin marketplace add viveksangeeth/brandcraft-pro
/plugin install brandcraft-pro@brandcraft-pro
```

### Claude Code (copy the skill)

```bash
git clone https://github.com/viveksangeeth/brandcraft-pro
cp -r brandcraft-pro/skills/brandcraft-pro ~/.claude/skills/
```

### claude.ai and the Claude desktop app

Download this repository as a ZIP, zip the `skills/brandcraft-pro` folder on its own, and upload it under **Settings → Capabilities → Skills**.

### Rendering tools

The skill renders posters with Python, Playwright and Pillow:

```bash
pip install -r requirements.txt
playwright install chromium
```

In the Claude apps with code execution these are usually set up for you.

## Try it

Just ask Claude, for example:

> Make an Onam greeting poster for my bakery, Sweet Root, in Thrissur. Logo attached. Malayalam and English.

> Design an offer poster for Green Leaf Salon: 20% off hair spa, valid till 31 March. Instagram and WhatsApp status.

> We're hiring two baristas at Kaapi Corner. Keep it minimal.

## The scripts

They live in [`skills/brandcraft-pro/scripts`](skills/brandcraft-pro/scripts) and work on their own too:

| Script | What it does |
|---|---|
| `render_poster.py poster.html out.png W H [--pdf out.pdf] [--scale 2]` | Renders a fixed-size HTML poster to PNG (and PDF for print). |
| `qa_poster.py out.png qa.png [--story]` | Overlays the 6% safe margin (and 9:16 story danger zones) and adds 25% / 12% thumbnails for the phone read test. |
| `contact_sheet.py A.png B.png C.png sheet.png` | Puts the concepts side by side, labelled A / B / C. |

## Contributing

Contributions are very welcome, and many don't need any code: a festival guide, cliché notes for an industry, a new language, or an example poster. See [CONTRIBUTING.md](CONTRIBUTING.md) and the issues labelled [`good first issue`](https://github.com/viveksangeeth/brandcraft-pro/labels/good%20first%20issue).

## License

[MIT](LICENSE) © Vivek Sangeeth. Fonts bundled in `examples/` are under the SIL Open Font License (see the license files next to them).
