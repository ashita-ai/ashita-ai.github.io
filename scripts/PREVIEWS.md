# Link previews

Run `bundle exec jekyll build` followed by `python3 scripts/check_rendered.py`.
Jekyll builds cards into the Pages artifact and the validation step checks every
rendered HTML file, even pages outside the sitemap. The GitHub Pages workflow
runs both steps on every publish.

## Local setup

Use Python 3.9 or newer with `python3 -m pip install -r scripts/preview-requirements.txt`
in your project environment. New or changed cards also need Google Chrome or
Chromium. Set `CHROME` to the executable path if automatic discovery fails.

After cloning, run `git config --local core.hooksPath .githooks` to enable the
pre-commit check. The hook builds a temporary copy of the Git index so partial
staging stays intact. It leaves your files and staged changes alone.

## Publishing a page

- Give the page a title and a description. Link new content from a reader-facing
  page. List new public landing pages in the sitemap. Posts, projects, topics and
  By the Numbers guides have their own collection rules.
- Jekyll assigns a card path when a page has no image. The build also picks up
  standalone HTML pages and gives redirects their destination’s card.
- Reserve `assets/images/og/*.png` for generated cards. For custom photography,
  put a 1200 × 630 JPEG or PNG under `assets/images/` outside that directory
  and set `image.path` and `image.alt` in front matter.
- Run `python3 scripts/generate_og_images.py` after a build to refresh the
  optional checked-in cache. Pass one filename such as `btn-venture-math.png`
  to force just that render. Only cache material intended for publication.

Image URLs carry a content hash. A sharing service can still retain a previously
fetched page until it requests the URL again.

Run `python3 scripts/test_preview_build.py` to repeat the December 14 regression
test. It deliberately excludes the essay image in a temporary Jekyll build and
checks that the card is recreated for the published post.
