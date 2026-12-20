# Jason Sami — portfolio

One page, no framework, no build step. Arabic first (RTL) with an English toggle.
Deployed on GitHub Pages at <https://cleversami9-bit.github.io/Jason-portfolio/>.

## Files

```
index.html            the page: hero, how I work, project grid mount, footer
assets/style.css      all styles (light and dark, RTL and LTR, print)
assets/app.js         language toggle and the project grid renderer
data/projects.js      every project on the page, in one place
cv.html               CV source; cv.pdf is printed from it
```

## Add a project

Open `data/projects.js` and add one line to `PROJECTS`:

```js
{ theme: "nlp", repo: "repo-name", line: { ar: "سطر واحد صادق", en: "one honest line" }, metric: { ar: "…", en: "…" }, demo: "https://cleversami9-bit.github.io/repo-name/" },
```

`theme` is one of the ids in `PROJECT_THEMES` (`nlp`, `ml`, `vision`, `services`, `web`).
Leave `demo` as `""` when the repo has no live page; the card then shows only the repo link.
The project count and the live-demo count in the hero update themselves.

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

`?lang=en` opens the English version directly.

## CV

`cv.html` is a print-ready A4 page. `cv.pdf` is generated from it:

```bash
google-chrome --headless --no-print-header-footer --print-to-pdf=cv.pdf cv.html
```
