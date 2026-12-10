# Finova — website

Static site (HTML + one CSS file + one small JS file, no frameworks).

## Pages
`index.html` · `sherbimet.html` · `rreth-nesh.html` (new) · `kontakt.html` · `privatesia.html` (new) · `404.html`

## Editing
All pages are generated from `tools/build.py` (shared header, footer, SEO tags, structured data).
Edit the text/data there, then run:

```
python3 tools/build.py
```

Styles: `assets/css/style.css` · Animations & interactions: `assets/js/main.js`

### Scroll animations
Add `data-reveal="up|down|left|right|zoom|blur|flip|tilt|mask|wipe"` to any element.
Headings with `data-split` animate word by word. `data-stagger=".1"` on a parent staggers its children.
`data-parallax=".1"` moves an element with scroll; `data-count="320"` counts a number up.

### Contact form
The form on `kontakt.html` posts to Formspree (`https://formspree.io/f/mdezabey`).
Messages arrive in the inbox of the Formspree account owner. To change it, edit the
`action` / `data-endpoint` URL on `#contact-form` in `tools/build.py` and rebuild.

### Still to add when the client provides it
- `SOCIAL` links at the top of `tools/build.py` (icons stay hidden while empty)
- Team photos/bios and real office photos on `rreth-nesh.html`
- Testimonials (only with written permission)
- If the final domain is not `finova-ks.com`, change `SITE` in `tools/build.py` and rebuild
- Legal review of the privacy policy
