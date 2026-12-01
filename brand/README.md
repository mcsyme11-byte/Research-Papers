# MS Papers / Research logo

MS Papers / Research's logo is its **mission patch**: a research paper with its corner folded, an airfoil as its
figure, lines of text and a magnifying glass over the page, inside a green inner ring (green marks a current
project), with "MS PAPERS · RESEARCH" and the start year, 2026, on a brass-rimmed navy ring, in the shared
navy-and-brass style of the developer's other projects. It was drawn for the developer's portfolio site
(mcsyme11-byte.github.io, commit 6937d48) and adopted here on December 1, 2026. **This folder is the master copy**:
when the patch changes, it changes here first, and the portfolio copies the new files.

The centre is original line art drawn for this project, not taken from an icon set. The lettering is converted to
outlines from Gelasio (SIL Open Font License), so the SVGs look the same on every device without a font.

## Files

| File | What it is |
|---|---|
| `patch/ms-papers-patch.svg` | The patch as a vector, lettering as outlines |
| `patch/ms-papers-mark.svg` | The mark: rim, inner ring, page and magnifying glass, no lettering |
| `patch/ms-papers-mark-small.svg` | The small mark: the page alone |
| `export/ms-papers-patch-1024.png`, `-512`, `-256`, `-128` | **The patch PNGs to use**, transparent background |
| `export/ms-papers-mark-128.png`, `-64` | **The mark PNGs to use** |
| `export/ms-papers-mark-small-32.png`, `-24`, `-16` | **The small mark PNGs to use** |
| `build_papers_patch.py` | Draws the three SVGs (see "Changing the patch") |

## Which version, by size

| Shown at | Use |
|---|---|
| 64 px and larger | the patch |
| about 32–63 px | the mark |
| 16–31 px | the small mark |

Use the PNG nearest above the size shown, for example the 256 px file shown at 160 px.

## Where it is used

- The top of the main `README.md` (256 px file, shown at 160 px, centred).
- The cover of every paper's PDF (512 px file, shown at 46 mm).
- The published papers page (256 px) and its browser icon (small mark, 32 px).

## Changing the patch

1. Run `python3 brand/build_papers_patch.py <Gelasio regular .woff or .ttf>`. The font comes from the npm package
   `@fontsource/gelasio`. The script writes to `brand/patch/`.
2. Render the PNGs again from the SVGs, with a transparent background, at the sizes listed above.
3. Never edit the files by hand. A change to how the patch looks starts as a mock-up the developer approves; the
   ring wording is set in the script.
4. Send the portfolio chat a hand-off so the site copies the new files.

## Credit

© 2026 Malcolm Syme · mcsyme11@gmail.com. "MS Papers / Research" and its patch are marks of Malcolm Syme. They are
not covered by the Creative Commons licence on the papers (`LICENSE.md`).
