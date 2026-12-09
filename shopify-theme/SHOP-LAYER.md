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

## The mark: the ARVERNA label
The "a." mark was retired because it clashed with another brand. Its replacement is the label: ARVE over RNA, stacked in a box (`snippets/av-label.liquid`, styles `.av-lbl` in `assets/av-brand.css`).
- **Full size:** the loading screen, the end of "long story short", the menu watermark and the top of the poster maker.
- **Inline** (`render 'av-label', inline: true`): where "a." used to start a phrase. The hero, the shop index, the quiz answer and the poster field use it.
- **Copy:** no "a." phrases and no square full stops.
  - Index title: "it's all on the label."
  - Quiz: "the answer is always arverna."
  - "Long story short" ends with "it was on the label all along."
  - Club: "the label club." and "join the list."
  - Cart: "your bag."
