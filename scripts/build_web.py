"""Rebuild www/index.html from scripts/template.html and scripts/seed-state.json."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
tpl = (root / "scripts" / "template.html").read_text(encoding="utf-8")
state = json.loads((root / "scripts" / "seed-state.json").read_text(encoding="utf-8"))
data = json.dumps(state, ensure_ascii=False).replace("<", "\\u003c")
(root / "www" / "index.html").write_text(tpl.replace("/*STATE*/", data), encoding="utf-8")
print("www/index.html rebuilt with", len(state["games"]), "games")
