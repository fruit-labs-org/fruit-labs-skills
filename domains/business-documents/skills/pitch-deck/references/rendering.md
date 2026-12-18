# Rendering the deck

## Choose
| Tool | Use when | Trade-off |
|---|---|---|
| Marp (Markdown → HTML, PDF, PPTX) | You're starting from scratch, want fast iteration, or a diffable source | The PPTX is image-based by default, so it isn't editable. `--pptx-editable` is experimental. |
| python-pptx | The user has a branded `.pptx` template, or needs an editable PPTX | More code. Layout is limited to the template's placeholders. |
| The user's slide app | The user wants to design by hand | The agent supplies the copy and notes only. |

Ask before installing or downloading anything. `npx` fetches Marp CLI from npm.

## Marp
Slides are separated by `---`. Speaker notes are HTML comments (Marpit's presenter notes).
```bash
npx @marp-team/marp-cli@latest deck.md -o deck.html      # HTML (no browser needed)
npx @marp-team/marp-cli@latest deck.md --pdf             # PDF (needs Chrome, Edge or Firefox)
npx @marp-team/marp-cli@latest deck.md --pdf --pdf-notes # PDF with notes as annotations
npx @marp-team/marp-cli@latest deck.md --pptx            # PPTX
npx @marp-team/marp-cli@latest deck.md --notes           # export the notes as text
# local images: add --allow-local-files (trusted Markdown only; the Marp README flags it as a security risk)
```
Marp CLI needs Node.js v18 or newer.

## python-pptx (latest PyPI release 1.0.2)
Not stdlib. Ask before `pip install python-pptx`. This snippet wasn't run in this repo's checks, so test it on the user's machine.
```python
from pptx import Presentation

prs = Presentation("brand-template.pptx")        # or Presentation() for blank
layout = prs.slide_layouts[1]                     # inspect layouts first; names vary per template
for s in slides:                                  # slides = [{"title":..., "body":[...], "notes":...}]
    slide = prs.slides.add_slide(layout)
    slide.shapes.title.text = s["title"]
    body = slide.placeholders[1].text_frame
    body.text = s["body"][0]
    for line in s["body"][1:]:
        body.add_paragraph().text = line
    slide.notes_slide.notes_text_frame.text = s["notes"]
prs.save("deck.pptx")
```
List the layouts first: `for i, l in enumerate(prs.slide_layouts): print(i, l.name)`.

## Proof checks after export
- [ ] Open the PDF and look at every page. With poppler installed, `pdftoppm -png -r 60 deck.pdf page` makes thumbnails to inspect.
- [ ] No text overflows a box, and no slide holds more than one idea.
- [ ] The fonts render as intended. Fallback fonts change the line breaks.
- [ ] Charts are readable at laptop size. Axis labels are present and units are stated.
- [ ] The file size is reasonable for email (compress images before export).
