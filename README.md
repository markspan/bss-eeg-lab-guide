# BSS lab guide

A modular guide to the EEG and eye-tracking labs of the Faculty of Behavioural
and Social Sciences, University of Groningen (labs H-176, H-180, H-184, H-186
and cap room H-171, Heymans building).

**Site:** https://markspan.github.io/bss-eeg-lab-guide/

The pages are written for the
[E-department research wiki](https://rug-gmw.github.io/E-department-research-wiki/)
(Jekyll, Just the Docs theme) and can be copied into it as they are.

## Contents

| Path | What |
|---|---|
| `lab-guide/` | The pages, with Just the Docs front matter (`title`, `parent`, `grand_parent`, `nav_order`) |
| `assets/images/lab-guide/` | Photos and the lab wiring diagram (SVG) |
| `tools/build_preview.py` | Renders all pages into one self-contained HTML preview, without Jekyll |
| `tools/preview_template.html` | Page template for the preview |
| `_config.yml`, `_sass/`, `index.md` | Jekyll settings, Groningen colours and home page for the stand-alone GitHub Pages site |

## Adding the section to the wiki

Copy `lab-guide/`, `assets/images/lab-guide/` and `assets/ASIO4ALL_2_22.exe` into the root of
`rug-gmw/E-department-research-wiki` (not `_config.yml`, `_sass/` or `index.md`:
the wiki has its own). Links from the guide to other wiki pages are absolute
links to the live wiki, so they work in both places. The section appears in the sidebar as
"Lab guide" (`nav_order: 3`), between "Tools & methods" and "Analysis pipelines".

## Open questions

Unresolved points are marked in the pages as `> **TODO:** ...` blockquotes:

    grep -rn "TODO" lab-guide/

## Preview

    pip install markdown pyyaml
    python tools/build_preview.py . preview/index.html

## Licence

Text and images: [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/), see `LICENSE`.
