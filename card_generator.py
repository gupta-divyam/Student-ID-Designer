from pathlib import Path

folder = Path(__file__).parent


def load():
    page = (folder / "template.html").read_text(encoding="utf-8")
    css = (folder / "style.css").read_text(encoding="utf-8")
    return page.replace("{{css}}", css)
