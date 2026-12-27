# Jason Sami — portfolio

One page, no framework, no build step. English and Arabic, one toggle apart: the page opens in
English and remembers the language a visitor picks. Deployed on GitHub Pages at
<https://cleversami9-bit.github.io/Jason-portfolio/>.

## Files

```
index.html            the whole page: markup, styles, the EN/AR strings and the project list
cv.html               CV source; cv.pdf is printed from it
cv.pdf                the CV the site links to
assets/og.jpg         the 1200x630 image shown when the link is shared
assets/shots/         the screenshots used by the project cards
```

`assets/style.css`, `assets/app.js` and `data/projects.js` are the earlier split version of the
page. `index.html` no longer loads them; everything they held now lives inside `index.html`.

## Add a project

Open `index.html`, find `const projects = [` near the bottom, and add one entry:

```js
{
  id: 30,
  category: 'ai-ml',                     // ai-ml | web-db | mobile | automation | design-3d
  categoryLabel: { en: 'AI & ML', ar: 'ذكاء اصطناعي' },
  title: { en: 'Name', ar: 'الاسم' },
  desc: { en: 'One honest line.', ar: 'سطر واحد صادق.' },
  stack: ['Python'],
  visual: { en: 'What the drawing shows', ar: 'ما يظهر في الرسم' },
  visualType: 'nlp',
  image: 'assets/shots/30.jpg',          // a real screenshot; leave the key out to fall back to a drawing
  repo: 'https://github.com/cleversami9-bit/repo-name',
  url: '',                               // the live page, empty when there is none
}
```

The project count and the live-demo count on the page update themselves.

## Rules for the content

- Every number on the page comes from a run of the code in the linked repo, and the repo
  carries the command that reproduces it. No number is typed from memory.
- Say what is mocked. The storefronts use placeholder products and take no payment;
  synthetic datasets are labelled synthetic in their READMEs.
- No testimonials, no invented experience, no claims about users or traffic.

## Preview locally

```bash
python3 -m http.server 8000
# open http://localhost:8000/
```

## CV

`cv.html` is a print-ready A4 page. `cv.pdf` is generated from it:

```bash
google-chrome --headless --no-print-header-footer --print-to-pdf=cv.pdf cv.html
```
