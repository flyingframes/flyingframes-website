# Flying Frames website: source

- `src/` holds the page builder (`build.py` plus page modules) and the home page fragments.
- `assets/` holds shared CSS, JS and images.
- Run `./make_dist.sh` to build every page and produce `dist/`, the exact files that go live.
- To publish: copy `dist/` over the `main` branch and push. Hostinger deploys `main` into public_html.
- `Flying-Frames-Website-Status.md` records design decisions.
