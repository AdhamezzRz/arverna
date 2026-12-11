# ARVERNA shop layer

These files sit on the preview theme "ARVERNA a. rebrand (preview)" (190786044224). They load from `layout/theme.liquid` just after `av-wish.js`.

| File | What it does |
|---|---|
| `assets/av-wish.js` / `.css` | Wishlist: a dot-matrix heart that fills square by square, a burst of squares, and the product photo flying into the header heart. The heart also sits beside the add-to-bag button. |
| `assets/av-shop.js` / `.css` | Pixel bag, account and burger icons. Numbered menu with a marquee, a tilted label watermark and wishlist/instagram tiles. Square size chips. An "add to bag" button with a 12-square loader. A sticky buy bar. A bag sheet with a free-delivery meter, "pairs well with" picks and a subtotal. The cart page restyled as "your bag." |

## Settings it reads
- `settings.enable_free_shipping_notification` and `settings.free_shipping_threshold_value` (in cents) feed `window.AV_FREE`, which drives the meter.
- `settings.social_media_instagram_url` feeds `window.AV_IG`.

## Checkout (Admin → Settings → Checkout → Customize)
The checkout can't be themed from code on the Grow plan, so set these in the editor:
- Logo: keep the existing ARVERNA wordmark.
- Background: `#F5F2EC` (ivory). Order summary background: `#DDDDDA`.
- Text and accent colour: `#2A2A28` (ink).
- Buttons: `#2A2A28` with `#F5F2EC` text.
- Corner radius: none. Font: Archivo, if it is offered.

## Safe to remove
Delete the three `av-shop` lines in `layout/theme.liquid` and the theme goes back to the wishlist-only state.

## The mark: the orbit (a•)
The "a." mark was retired because it clashed with another brand. Its replacement keeps the idea (a lowercase a and one round dot) but the dot sits at the a's top-right shoulder like a moon (`snippets/av-label.liquid`, styles `.av-lbl` in `assets/av-brand.css`).
- **Motion:** the dot drifts round the a as the page scrolls (`--av-orb`, set in `av-brand.js`). It swings in on the loading screen and in the reel's cut between clips, and spins once when a linked mark is hovered. All of this is off under reduced motion.
- **Full size:** the loading screen, the end of "long story short", the menu watermark, the reel cut, the poster maker and the footer band.
- **Inline** (`render 'av-label', inline: true`): it reads as the word "a" at the start of a phrase. The reel, the shop index, the quiz answer and the poster field use it.
- **Header:** phones show the mark alone; from 750px the mark is followed by ARVERNA. The old logo image stays in the header settings but is hidden by `av-shop.css`.
- **Favicon:** `assets/av-favicon.png`, linked from `layout/theme.liquid` (the favicon setting is no longer read).
- **Hang tags:** every product card wears a small tag with the mark, carrying the card's badge text (sale, sold out). Tags swing with scroll speed (`--av-sw`, `av-shop.js`).
- **Footer band:** the mark, huge, rising out of the bottom of every page, with "everything orbits around you".
- **Copy:**
  - Index title: "a wardrobe, line by line."
  - Quiz: "the answer is always arverna."
  - "Long story short" ends with "everything orbits around you."
  - Club: "the orbit club.", "make your own poster." and "join the list."
  - Menu marquee: "in orbit / arverna".
  - Cart: "your bag."

## The reel (home page hero)
`sections/av-reel.liquid` with `assets/av-reel.css` and `assets/av-reel.js`. A stories-style video hero that replaces the old hero (still in the template, disabled).
- Each clip is a block: video (from Files), product or link, and the line after the mark.
- On phones: tap right/left to move, hold to pause, swipe, double tap to save the clip's product to the wishlist. Clips cut through the mark.
- On desktop: a deck with the playing clip in the middle and the neighbours greyed at the sides.
- Only the clip on screen and the next one load. Each plays up to 9 seconds.
- Clip-to-product links are a best guess and can be changed in the theme editor.

## Icons, shipping line and a calmer home page
- **Icons** (`av-shop.js`, `av-wish.js`): thin line icons, stroke 1.55, drawn as inline SVG. The menu is two lines (the lower one short) that cross into an X when the drawer opens. The bag gets a small dot, the orbit, once something is in it. The heart fills from the centre when a piece is saved.
- **Shipping line** (`ticker()` in `av-shop.js`): the announcement bar's messages run as one slow, endless line joined by dots. Arabic and Hebrew text travels left to right so each sentence arrives from its start. It pauses on hover or touch and stands still for reduced motion. Edit the messages in the announcement bar as usual.
- **Home page**: the orbit club, the quiz and the collection links are switched off (Theme editor → Home page; turn any back on there). The order is reel, Just Landed, the index, the looks, the scroll line, jackets, the strip.
- **Reel video**: each clip streams Shopify's adaptive HLS where the browser plays it (iPhone, Android, recent Chrome), so phones get a size that fits their screen and connection. Other browsers get the MP4.
