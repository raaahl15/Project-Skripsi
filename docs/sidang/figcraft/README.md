# Generator slide sidang (FigCraft)

These scripts add the detailed slides to the OneRoof sidang deck in FigCraft and rebuild the order and page numbers.
The deck file itself (`.figcraft`) and the student photo stay outside the repo in the local folder `Design Deck PPT UGM`.

- `gen_deck.py <out.json> <refs.json>` writes the FigCraft command list:
  - 12 new slides, each one duplicated from a template slide of the right section;
  - the Daftar Pustaka text;
  - the order of all 36 slides, their names and page numbers.

  It uses the node ids of the 2026-12-09 deck, so it only works on that version of the deck.
- `refs.py <keys> <refs.json>` takes entries from `thesis/main.bbl`, keeping the numbering of the naskah. `fixrefs.py <refs.json>` then corrects the entries that the simple parser gets wrong.
- `pipeline.ps1 <deck.figcraft>` runs everything:
  1. generate the commands;
  2. run them headless with `figcraft-cli run --in deck --out deck_out.figcraft`;
  3. export PNG checks of the new slides.
- `raster_pdf.py <in.pdf> <out.pdf> <jpeg-quality>` makes the raster version for SIMASTER (pages 1024 px wide; quality 52 gives about 1.9 MB).

All numbers on the slides are copied from the naskah (Bab I, III, IV, V).
