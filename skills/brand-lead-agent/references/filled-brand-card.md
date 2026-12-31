# A filled brand card (invented)

Pinewick is an invented company: one mechanic who repairs bicycles at offices. Copy this page, keep the headings and
change every line. A card like this takes about an hour, because most lines answer a question you already know. The blank
form is `brand-reference-card.md`.

```text
PINEWICK BRAND CARD, version 1, 2026-12-31. Changes to name, logo, colours or font: Ana decides.

ONE SENTENCE   Pinewick repairs your team's bikes in your office car park while you work.
NAME           Pinewick. Never PineWick, Pine Wick or "the Pinewick platform".
FOR            Office managers at companies with 30 to 300 people. The riders are the staff.
WE ARE / NOT   A repair visit / not a bike shop, not a subscription app.

LOGO           The word Pinewick with the wheel. Wheel alone only in squares under 64 px.
               Free space around it: the height of the P. Smallest: 96 px wide.
               Never: tilt, outline, shadow, on a photo without the paper box behind it.

COLOUR         ink #14231b    text on light          paper #fbfaf6  the page
               muted #56635b  dates, captions        mist #e6ece4   boxes, table heads
               forest #1f5c3a the one button, links  rust #9a3412   problems only, always with a word
               night #0d1511  dark page              sage #cfe3d6, moss #93a89a  text on night
               One forest button per screen. Rust is never decoration.

TYPE           One family: Inter. 400 for text, 600 for headings. Body 16 px or more. Sentence case. No italics.

PICTURES       Real hands, real bikes, daylight. No stock office smiles, no drawn mascots, no empty desks.
               Bikes of customers: plate and company sign out of the frame, or a written yes.

NUMBERS        Only ones from the job book, with the month: "61 bikes in November 2026".
```

## The voice: four switches

| Switch | Setting | So we write | Not |
|---|---|---|---|
| Plain or technical | plain, the part name once | "Your brake pads are worn. New ones: 18 euros." | "We replace worn friction components." |
| Warm or formal | warm, no jokes about money or safety | "Ana is in the car park until four." | "Our technician will be in attendance." |
| Sure or careful | sure about the work, careful about the future | "Done today. Check the chain again in spring." | "Guaranteed trouble-free all year!" |
| Short or complete | short first, detail one tap away | "12 bikes, one visit, one bill." | a paragraph on how visits are organised |

Shift one step per place, never two: a bill is more formal, a story post is warmer. The words stay the same.

## Five things that went out, before and after

| Where | Before | After | Which line of the card |
|---|---|---|---|
| Home page headline | Revolutionising workplace mobility | We fix your team's bikes while you work | One sentence |
| Button | Get started today! | Book a visit | One forest button, says what happens |
| Late visit, by message | We apologise for any inconvenience caused. | I am stuck at the last office. I will be with you at 11:20, not 10:30. Sorry. Ana | Warm, careful about the future |
| Price page | Flexible pricing tailored to you | 35 euros per bike, parts at cost, no contract | Numbers, plain |
| Story post | Thrilled to announce an exciting milestone!!! | 61 bikes in November. The most common problem: dry chains. Thirty seconds of oil fixes it. | Numbers with the month, give something |

## The colours, checked

`assets/palette.txt` holds this palette and the nine pairs Pinewick uses. All nine pass:

```text
$ python3 scripts/contrast_check.py --palette assets/palette.txt
ink on paper: 15.64:1  AA pass  AA-large pass  AAA pass  AAA-large pass
muted on mist: 5.25:1  AA pass  AA-large pass  AAA FAIL  AAA-large pass
paper on forest: 7.59:1  AA pass  AA-large pass  AAA pass  AAA-large pass
...
0 of 9 pairs fail AA
```

Ana first wanted a light amber button. With `amber #e0a030` and the line `paper on amber` in the file, `--suggest` said:

```text
paper on amber: 2.18:1  AA FAIL  AA-large FAIL  AAA FAIL  AAA-large FAIL
  paper on amber passes with amber #9b6a08
```

That amber reads as brown. She took forest instead. The script gives a colour that can be read, not one you like.
