# Vector Humanities brand kit

The mark is V and H on the covers of a book, seen from the spine and set in a cube. The letters are Gloock's own V and H, laid onto the two faces in perspective. The book's pages rise from the top of the spine as vectors, and the cube's other edges are drawn as a dashed frame, the vector space the book sits in. A second drawing, `vh-mark-open.svg`, shows the same book opened inside the cube, its pages fanning forward from the gutter; it is for secondary use.

| File | Use |
|:--|:--|
| `vh-mark.svg` | the mark; ink on light, light on dark (follows the browser's scheme and the site's `data-theme`) |
| `vh-mark-open.svg` | the open book, for secondary use |
| `avatar-1024.png` | organisation avatar: the mark in white on ultramarine |
| `banner-2560x720.png` | README banner |
| `social-card-1200x630.png` | link previews (copied to `assets/og-card.png`) |

The favicon (`assets/favicon.svg`) is `vh-mark.svg`.

Colours: ink #121212 on white, with grey #8c8c8c for the vectors and #c2c2c2 for the frame; on dark, #f2f1ec, #8f8f8a and #55554f. Ultramarine #1d2770 for the logo box and the avatar, and #2f3fae for the turning solid on the site; vermilion #e8452a for buttons and the solid's points; maple #e9c891 for the chip. Type: Gloock for the name and headlines, Literata for text, Familjen Grotesk for labels.

`src/mark/` holds the generators for the mark: `make_book.py` draws the cube, the covers and the open book; `make_serif.py` lays Gloock's V and H (outlines in `gloock-vh.json`) onto the faces. `src/cards.py` writes the HTML for the card, the banner and the avatar, which are rendered at their own sizes in headless Chrome.

The earlier mark, the rhombicuboctahedron from Luca Pacioli's *De divina proportione* (1509) after Leonardo's drawing, is kept in `mark-*.svg`, with its generators `src/poly.py`, `src/intarsia.py` and `src/export.py`. It survives on the site as the turning solid beside the lead text.
