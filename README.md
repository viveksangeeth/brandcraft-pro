<p align="center">
  <img src="assets/hero.png" alt="BrandCraft Pro: posters that look designed, not generated. Four example posters fanned out: an Onam café greeting, a salon offer, a Diwali silk shop greeting and a café hiring ad.">
</p>

<p align="center">
  <a href="https://github.com/viveksangeeth/brandcraft-pro/actions/workflows/check.yml"><img src="https://github.com/viveksangeeth/brandcraft-pro/actions/workflows/check.yml/badge.svg" alt="check"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-111?style=flat" alt="MIT license"></a>
  <img src="https://img.shields.io/badge/Claude-skill-d97757?style=flat" alt="Claude skill">
  <img src="https://img.shields.io/badge/Malayalam-supported-f5c542?style=flat" alt="Malayalam supported">
</p>

<p align="center">
  <b>A Claude skill that works like an art director for small businesses.</b><br>
  Brief → research → 10 ideas → 3 concepts → self-test → you pick → a full kit in every size.
</p>

---

## Made with BrandCraft Pro

Every poster below came out of the skill's workflow and is designed to feel like studio print work: real type craft, restrained inks, paper texture. They're HTML and SVG rendered with Playwright, so every word, price and logo is exact. Click any poster to see its source.

<table>
  <tr>
    <td width="50%"><a href="examples/onam-cafe/poster.html"><img src="examples/onam-cafe/poster.png" alt="Onam greeting for a café, printed in two inks on cream stock: ഓണം over a halftone sun, a line-drawn coffee tumbler and a gold kasavu border"></a></td>
    <td width="50%"><a href="examples/salon-offer/poster.html"><img src="examples/salon-offer/poster.png" alt="Salon offer as an editorial page: a huge cropped serif 20% with a red overprint and a side column of details"></a></td>
  </tr>
  <tr>
    <td><b>Festival greeting</b> · Malayalam + English<br><sub>Two-ink print look: a halftone sun, a kasavu border and one line-drawn tumbler.</sub></td>
    <td><b>Offer</b> · English<br><sub>An editorial page. The verified offer is the hero, with one red ink for accents.</sub></td>
  </tr>
  <tr>
    <td><a href="examples/diwali-silks/poster.html"><img src="examples/diwali-silks/poster.png" alt="Diwali greeting for a silk shop: ദീപാവലി ആശംസകൾ in rani pink above an arch of pink and gold silk borders"></a></td>
    <td><a href="examples/hiring-barista/poster.html"><img src="examples/hiring-barista/poster.png" alt="Café hiring ad: WE'RE HIRING TWO in heavy black type on orange, with the job details on a café order ticket"></a></td>
  </tr>
  <tr>
    <td><b>Festival greeting</b> · Malayalam + English<br><sub>No lamps, no fireworks. Pink and gold silk borders overprint into an arch.</sub></td>
    <td><b>Hiring</b> · English<br><sub>Information first: the job ad is a café order ticket.</sub></td>
  </tr>
</table>

<sub>All businesses in the examples are fictional.</sub>

## Why it's different

| | |
|---|---|
| ✍️ **Exact text, every time** | Posters are built as HTML and rendered with Playwright, so prices, phone numbers, dates and your logo are pixel-exact. No garbled AI lettering. |
| 🌴 **Malayalam done right** | Real Malayalam fonts (Anek Malayalam, Noto Sans Malayalam, Manjari), with conjuncts and chillu letters (ൻ ർ ൽ ൾ ൺ) proofread in the render. |
| 🚫 **No clichés** | It lists the tired tropes of your industry (fake 3D gold text, “SALE” starbursts, stock lamps and flower borders) and designs around them. |
| 📱 **Tested before you see it** | A 1-second read at feed and grid size, safe print margins, WhatsApp status and story crop zones, and every price and date checked character by character. |
| 🔒 **Never invents facts** | No made-up discounts, prices, phone numbers or claims. Missing details become clear placeholders. |
| 📦 **A full kit at the end** | Instagram 1080×1350 and square, story and WhatsApp status 1080×1920, print-ready A4/A3 PDF, and a wide banner on request. Each size is laid out again, not just cropped. |

## How it works

1. **Brief.** One round of questions, only for what's missing.
2. **Research.** What the best brands in your industry and region do, and an OFF-LIMITS list of clichés.
3. **Ten ideas.** Ten distinct layouts in one line each, then the best three with reasons.
4. **Three concepts.** Fully designed and truly different, not three colour swaps.
5. **Self-test.** Every concept is scored and fixed before you see it:

   <img src="assets/qa-example.png" alt="QA sheet: the poster with a safe-margin guide, next to 25% and 12% thumbnails for the phone read test" width="720">

6. **You pick.** A / B / C side by side. Nothing else gets built until you choose:

   <img src="assets/contact-sheet.png" alt="Contact sheet with three concepts labelled A, B and C" width="720">

7. **Full kit.** Every size you need, named consistently and ready to post or print.

## Install

**Claude Code, as a plugin**

```text
/plugin marketplace add viveksangeeth/brandcraft-pro
/plugin install brandcraft-pro@brandcraft-pro
```

**Claude Code, as a plain skill**

```bash
git clone https://github.com/viveksangeeth/brandcraft-pro
cp -r brandcraft-pro/skills/brandcraft-pro ~/.claude/skills/
```

**claude.ai and the Claude desktop app**

Zip the `skills/brandcraft-pro` folder and upload it under **Settings → Capabilities → Skills**.

**Rendering tools** (usually already there in Claude's code environment)

```bash
pip install -r requirements.txt
playwright install chromium
```

## Try it

> Make an Onam greeting poster for my bakery, Sweet Root, in Thrissur. Logo attached. Malayalam and English.

> Design an offer poster for Green Leaf Salon: 20% off hair spa, valid till 31 March. Instagram and WhatsApp status.

> We're hiring two baristas at Kaapi Corner. Keep it bold.

## The scripts

In [`skills/brandcraft-pro/scripts`](skills/brandcraft-pro/scripts). They work on their own too.

| Script | What it does |
|---|---|
| `render_poster.py poster.html out.png W H [--pdf out.pdf] [--scale 2]` | Renders a fixed-size HTML poster to PNG, and to PDF for print. |
| `qa_poster.py out.png qa.png [--story]` | Draws the safe margin (and 9:16 story danger zones) and adds 25% and 12% thumbnails. |
| `contact_sheet.py A.png B.png C.png sheet.png` | Puts concepts side by side, labelled A / B / C. |

## Contributing

Lots of contributions need no code at all: a festival guide, cliché notes for an industry, a new language, or a new example poster. See [CONTRIBUTING.md](CONTRIBUTING.md) and the issues labelled [`good first issue`](https://github.com/viveksangeeth/brandcraft-pro/labels/good%20first%20issue).

## License

[MIT](LICENSE) © Vivek Sangeeth. Fonts in `examples/fonts` are under the SIL Open Font License 1.1 (license files alongside).
