"""Run after a site build. Simulate an excluded post image in an isolated build."""
import json
import os
import subprocess
import tempfile
from pathlib import Path

from PIL import Image

from preview_metadata import Head, image_file

ROOT = Path(__file__).resolve().parents[1]
ARTICLE = "blog/two-projects-two-verifiers/index.html"
CARD = "assets/images/og/blog-two-projects-two-verifiers.png"


def check():
    # Preserve the normal exclusions. The initial deployment of this essay
    # accidentally still excluded its card when the post became public.
    exclusions = json.loads(subprocess.check_output(
        ["ruby", "-ryaml", "-rjson", "-e",
         'puts JSON.generate(YAML.load_file("_config.yml").fetch("exclude"))'],
        cwd=ROOT, text=True,
    ))
    with tempfile.TemporaryDirectory() as tmp:
        config = Path(tmp) / "hold.yml"
        config.write_text(json.dumps({"exclude": exclusions + [CARD]}))
        site = Path(tmp) / "site"
        subprocess.run(
            ["bundle", "exec", "jekyll", "build", "--quiet", "--config",
             f"_config.yml,{config}", "--destination", str(site)],
            cwd=ROOT, env=dict(os.environ, JEKYLL_ENV="production"), check=True,
        )
        head = Head((site / ARTICLE).read_text(encoding="utf-8"))
        image = head.meta["og:image"]
        assert image == head.image_src == head.meta["twitter:image"]
        assert head.meta["og:description"] == head.meta["twitter:description"]
        assert image_file(site, image) == (site / CARD).resolve()
        with Image.open(site / CARD) as im:
            assert im.size == (1200, 630)
            im.load()
        print("Verified that the published essay recovers its excluded card.")


if __name__ == "__main__":
    check()
