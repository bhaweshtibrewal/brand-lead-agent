# Worked example: one monthly brand audit

Everything here is invented. Company A sells a scheduling tool. Its card sets the primary accent for primary actions
only and the voice as plain, warm and exact.

## 1. Places checked (6)

| Place | Theme(s) | Checked |
|---|---|---|
| Home page and pricing page | light and dark | yes |
| Product sign-in screen | light | yes |
| Link preview of the home page | n/a | yes |
| Professional network company cover | n/a | yes |
| Short video channel banner | n/a | yes |
| Two directory listings | n/a | yes |

## 2. Contrast run

```
python3 scripts/contrast_check.py --palette palette.txt --require AA
muted-text on background-dark: 3.12:1  AA FAIL  AA-large pass  ...
1 of 10 pairs fail AA
```

## 3. Drift log (3 found)

| # | Where | What is wrong | Fix | Owner |
|---|---|---|---|---|
| 1 | Pricing page, dark theme | Muted text on the dark background is 3.12:1, below AA | Lighten muted text one step and re-run the check | Website frontend engineer |
| 2 | Video channel banner | The tagline sits outside the centre safe area and is cut on phones | Re-export from the banner template, layout "centre" | Brand designer |
| 3 | Directory listing | The feature is written "Smart-Slots" with a capital and a hyphen | Rename to "smart slots" per the naming rules | Social media manager |

## 4. Verdicts

- Pricing page: `FIX` 1. Lighten the muted text token.
- Banner: `FIX` 1. Move the tagline into the safe area.
- Directory listing: `FIX` 1. Correct the feature name.
- Everything else: `SHIP`.

## 5. Report

Places checked: 6. Drifts found: 3. Fixed this week: 1 (the directory text). Open: 2, each with an owner and a date.
