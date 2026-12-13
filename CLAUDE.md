# Found by Mel – Pinterest pins (branch `pins`)

This branch holds Found by Mel's Pinterest pin images, the pin maker and the pin log. It is never merged into `main`, so nothing here changes the live site. Push pin work to `pins` only.

## Pin rules
- Channel: Buffer organisation "My organization", channel **MelBrownUK** (6b158d295ead0a865d347658) only. Board: **Gym Essentials** (boardServiceId 201184377043375522).
- Every pin links to exactly `https://foundbymel.co.uk/gym-essentials`. Never anchors, other pages, Amazon links, shorteners or tracking tags: varied URLs got plainlydone.co.uk blocked as spam.
- Pace: at most one Found by Mel pin a day, 3 a week, in the channel's Buffer queue slots (Wed, Thu, Fri). Never shareNow.
- Buffer free plan: 10 scheduled posts across the whole account. Plainly Done keeps up to 5; Found by Mel uses the rest, never more than 5.
- Words: only claims from the product's card on gym-essentials.html. "I use" only for items tagged "I use this"; "Mel's pick" items are picks, not things Mel owns. UK English. End every description with "Image made with AI." (one AI label only) and #ad plus two relevant hashtags.
- Images: AI product photos in a gym setting with the brand logos kept; product is the focus. Check every pin image at full size (product shape, logo, nothing cut off) before scheduling.
- Rotation: don't pin the same product twice within 14 days; favour products with the fewest pins. Back to Strong (Mel's own app) gets at most one pin a week.

## Files
- `pins/pins.json`: log of every pin (status ready / scheduled / posted).
- `pins/photos/<product>.png`: source photos. `pins/img/<id>.jpg`: finished pins, served to Buffer from
  `https://raw.githubusercontent.com/melissab8/foundbymel-website/pins/pins/img/<id>.jpg`.
- `tools/pins/make_pins.py pins.json OUTDIR`: renders pins (run `npm i` in tools/pins first for the fonts).
