# Brand reference card

The blank form. See `filled-brand-card.md` for a complete one. One page. Designers and agents read it before every asset.

```
BRAND REFERENCE CARD, version <n>, <date>

LOGO
  Versions: full lockup, mark only, on light, on dark
  Clear space: <rule, e.g. the height of the mark on every side>
  Minimum size: <px> on screen
  Never: rotate, recolour, stretch, outline, add effects, place on busy images

COLOUR (roles, not just values)
  Background light: <hex>      Background dark: <hex>
  Text on light: <hex>         Text on dark: <hex>
  Primary accent: <hex>  used for: <primary actions, key highlights>
  Secondary accents: <hex list>  used for: <categories, charts>
  Status colours: <hex list>  used for: <success, warning, error only>

TYPE
  Headings: <font, weights>
  Body: <font, weights>
  Code: <font>
  Rules: <sentence case headings, no italics for emphasis, etc.>

IMAGERY
  Style: <illustration style, photography rules, generated art rules>
  Subjects: <what appears, what never appears>
  Labels in images: <how example names are shown>

VOICE IN VISUALS
  Words on images: <short, plain, no hype>
  Numbers: <only real, sourced numbers>

VOICE AND NAMING
  Voice in three adjectives: <e.g. plain, warm, exact>
    Do: <one line that sounds like us>      Don't: <one line that does not>
  Product and feature names: <how names are formed; a feature is a plain noun, not a brand>
  Capitalisation: <brand name casing; sentence case for features>
  Words we never use: <hype words, jargon, words that mean something else in our field>

DON'T
  <the five most common mistakes, with a picture or example of each>

OWNER DECISIONS
  Changing the logo, core colours, fonts or overall look needs the owner's yes.
```

## Tips

- Give each colour a role. "Use the accent only for the one primary action" prevents most drift.
- Keep a small "good" and "bad" gallery next to the card.
- Version the card and date every change.
- Brand drift is as often verbal as visual. Review headlines and names against the voice and naming block too.
- Check the pairs you use with `scripts/contrast_check.py --palette <file> --suggest`. Write them in the file: `muted on paper`.
