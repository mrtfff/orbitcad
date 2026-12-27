import json
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


def test_formula_registry_complete():
    path = os.path.join(ROOT, "formuller", "formuller.json")
    with open(path, encoding="utf-8") as f:
        data = json.load(f)
    assert data["count"] == len(data["formulas"]) >= 100
    ids = [f["id"] for f in data["formulas"]]
    assert len(ids) == len(set(ids))
    for f in data["formulas"]:
        for key in ("id", "category", "name_tr", "name_en", "latex", "variables", "assumptions", "code"):
            assert key in f
            if key != "code":
                assert f[key]
    cats = {f["category"] for f in data["formulas"]}
    for required in ("01-gravitasyon", "02-iki-cisim", "03-kepler", "04-firlatma", "05-kacis-soi", "06-donen-gezegen", "07-basiklik-j2", "08-atmosfer", "09-itti", "10-carpisma", "11-sayisal", "12-kucuk-gezegenler"):
        assert required in cats
