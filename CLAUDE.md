# Found by Mel – Pinterest pins (branch `pins`)

This branch holds Found by Mel's Pinterest pin images, the pin maker and the pin log. It is never merged into `main`, so nothing here changes the live site. Push pin work to `pins` only.

## Pin rules
- Channel: Buffer organisation "My organization", channel **MelBrownUK** (6b158d295ead0a865d347658) only. Board: **Gym Essentials** (boardServiceId 201184377043375522).
- Every pin links to exactly `https://foundbymel.co.uk/gym-essentials`. Never anchors, other pages, Amazon links, shorteners or tracking tags: varied URLs got plainlydone.co.uk blocked as spam.
- Pace: exactly one Found by Mel pin a day, every day (Mel, 23 Dec 2026), at 20:34 Europe/London, using customScheduled with dueAt. Never two on one day. Never shareNow.
- Buffer free plan: 10 scheduled posts per channel. MelBrownUK has its own 10, separate from the other channels.
- Words: only claims from the product's card on gym-essentials.html. "I use" only for items tagged "I use this"; "Mel's pick" items are picks, not things Mel owns. UK English. Affiliate items: #ad plus two relevant hashtags. Back to Strong is Mel's own app: say so instead of #ad, present it as a gym app for anyone, and make no health claims. Add "Image made with AI." only when the photo is AI-made (gloves, water bottle, shaker, gym bag, shoulder bag); Mel's own photos (sports bra, socks, creatine, headphones) and the app screenshot don't get it.
- Images: product is the focus, brand logos kept, no cluttered props. Mel's own photos and AI product photos are both fine; never Amazon listing photos. Check every pin at full size (product shape, logo, spelling, nothing cut off or overlapping) before scheduling.
- Rotation: go through every product on the shelf before repeating one, longest since its last pin first (10 products = each about every 10 days). Never the same product twice in 7 days. Back to Strong at most once a week.
- New every week: every pin made on a Sunday is a new design with new words. Never repost an old image, headline or title. The week's 7 pins use 7 clearly different styles (layout, colour, type and photo treatment, not just a colour swap), and none repeats a style used in the previous 2 weeks (see "style" in pins.json). Keep them recognisably Found by Mel: brand colours and fonts from tools/pins/fonts.css and the tag logo.
- Shelves: a pin goes to the board that matches its shelf and links to that shelf's page. The only shelf so far is Gym Essentials.

## Files
- `pins/designs/<id>.html`: one standalone 1000x1500 design per pin. Render: `python3 tools/pins/render_html.py OUTDIR pins/designs/<id>.html`. Mark text with `data-t` so the renderer checks it stays on the page.
- `pins/pins.json`: log of every pin (status ready / scheduled / posted).
- `pins/photos/<product>.png`: source photos. `pins/img/<id>.jpg`: finished pins, served to Buffer from
  `https://raw.githubusercontent.com/melissab8/foundbymel-website/pins/pins/img/<id>.jpg`.
- `tools/pins/make_pins.py pins.json OUTDIR`: the original single-template maker, kept for reference (both makers need `npm i` in tools/pins first for the fonts).
