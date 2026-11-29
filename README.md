# Ján Janda - professional portfolio

A static Slovak/English portfolio for full remote B2B collaboration in software development, AI automation and web solutions. The paper and olive visual identity is shared with the downloadable one-page profiles.

## Run locally

Open `index.html` directly, or serve the repository with Python:

```sh
python -m http.server 8765 --bind 127.0.0.1
```

Visit `http://127.0.0.1:8765/`. No JavaScript packages or build step are needed to use the website.

## Visitor guide

- Choose SK/EN in the header. The explicit `?lang=en` or `?lang=sk` URL takes precedence over a saved preference, making the language shareable.
- Open the DrinkWater Ritual, Optotune Cockpit or AI SITES case study from the introduction. The personal projects link to their public source and verification material. The Cockpit case study links to Optotune’s public release notes and download page. Case study URLs include the selected language and the case fragment.
- Open the measurement diagnostics example from the AI workflows section to inspect a bilingual HTML report with synthetic data.
- Open the AI Garage project under Selected projects to view the standalone `packet-api.html` walkthrough. For its live Swagger console, run `./scripts/Start-PortfolioSwagger.ps1` from the private PacketParser_WebAPI repository and open the walkthrough locally. The public portfolio does not connect to a visitor’s local services.
- Expand the technical catalogue under Professional experience to use the filters or open a work area. Close its dialog with the close button, Escape or the backdrop.
- Open the notes for short articles on automation and device diagnostics. Each note has a shareable URL such as `?lang=en#note-debugging` that opens the matching disclosure.
- The automation note links to the diagnostics demo so readers can compare the Python calculation with the AI-assisted summary.
- Download a language-specific PDF profile or the English Word CV from About.
- Use the collaboration section's LinkedIn action to start a conversation. The website does not submit messages or collect form data.

The Slovak work areas and full notes are also in the initial HTML, so they remain readable without JavaScript. Dynamic language selection, filters and modal dialogs need JavaScript.

## Checks and exports

```sh
node --test tests/*.test.cjs
python scripts/export-diagnostics-demo.py
python scripts/export-profiles.py
python scripts/package-share.py
```

Tests use the Node.js standard library. Profile export uses ReportLab and the installed Windows Arial/Georgia fonts. PDFs are generated from the website's own `CONTENT`, which keeps wording aligned. Re-export after changing profile text. The share archive includes the site, the diagnostic demo, the two PDFs, the English Word CV and opening instructions.

See [tests/README.md](tests/README.md) for the reproducible browser smoke page and its limits. Local checks used the bundled Python runtime by absolute path; the `python` commands above require a working Python installation on the contributor's PATH.

`backups/portfolio-v0.1.zip` is the immutable original snapshot. `output/share/jan-janda-portfolio-v1.0.zip` is the client-facing handoff package, not a deployment record.

## Maintenance

Edit both languages inside `const CONTENT` in `index.html`. Keep project/note IDs aligned and update the corresponding initial Slovak HTML when changing content. Note links use stable IDs. Retain the strict SK/EN preference allowlist.

Work areas describe personal experience; they are not invented client case studies. The portfolio itself is the concrete AI SITES web example. Public CV dates, availability, company details and quantified project results require confirmed source information.

## GitHub Pages

Public portfolio: [pukac.github.io](https://pukac.github.io/). The English entry point is [pukac.github.io/?lang=en](https://pukac.github.io/?lang=en).

GitHub Pages builds and deploys the `master` branch. Check the repository's **pages build and deployment** Actions run for the release commit, then verify the public HTML and the PDF and Word downloads. A successful local test alone does not verify a deployment.

The public downloads live in `output/pdf/` and `output/cv/`. Local collaboration context, backups and review archives are excluded by `.gitignore`.
