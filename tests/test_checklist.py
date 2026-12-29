import io
import json
import pathlib
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "skills/backend-hardening-engineer-agent/scripts"))
import checklist as cl  # noqa: E402


def write_tree(files):
    d = pathlib.Path(tempfile.mkdtemp())
    for name, text in files.items():
        (d / name).write_text(text, encoding="utf-8")
    return d


def test_twelve_checks():
    checks = cl.load_checks()
    assert [c["id"] for c in checks] == [f"BH-{i:02d}" for i in range(1, 13)]


def test_report_blocks_on_high_fail():
    answers = {c["id"]: {"state": "pass"} for c in cl.load_checks()}
    answers["BH-07"] = {"state": "fail", "note": "seat count uses read then write"}
    f = write_tree({"a.json": json.dumps(answers)}) / "a.json"
    buf = io.StringIO()
    assert cl.main(["report", str(f)], out=buf) == 1 and "BLOCKING: BH-07" in buf.getvalue()


def test_low_fail_does_not_block():
    answers = {c["id"]: {"state": "pass"} for c in cl.load_checks()}
    answers["BH-12"] = {"state": "fail", "note": "list does not revert"}
    f = write_tree({"a.json": json.dumps(answers)}) / "a.json"
    assert cl.main(["report", str(f)], out=io.StringIO()) == 0


def test_hints_find_each_kind():
    d = write_tree({
        "app.ts": "const k = process.env.NEXT_PUBLIC_STRIPE_SECRET\ncache.set('k', v)\n"
                  "db.query('select * from orders where id = $1')\nstripe.charges.create({amount})\n"
                  "save(file.originalname)\n",
        "client.py": "requests.get(url)\n",
    })
    found = {cid for _, _, cid, _ in cl.hint_scan(d)}
    assert found == {"BH-02", "BH-03", "BH-06", "BH-08", "BH-09", "BH-11"}


def test_hints_quiet_on_safe_code():
    d = write_tree({
        "app.ts": "cache.set('k', v, 'EX', 60)\ndb.query('select * from orders where id = $1 and owner_id = $2')\n"
                  "stripe.charges.create({amount}, {idempotencyKey: key})\n",
        "client.py": "requests.get(url, timeout=10)\n",
    })
    assert list(cl.hint_scan(d)) == []


def test_hints_exit_zero():
    d = write_tree({"x.py": "requests.get(url)\n"})
    buf = io.StringIO()
    assert cl.main(["hints", str(d)], out=buf) == 0 and "1 hint(s)" in buf.getvalue()


def test_untouched_template_is_not_reviewed():
    buf = io.StringIO()
    cl.main(["template"], out=buf)
    f = write_tree({"a.json": buf.getvalue()}) / "a.json"
    rep = io.StringIO()
    assert cl.main(["report", str(f)], out=rep) == 3
    assert "NOT REVIEWED:" in rep.getvalue()


def test_unknown_high_blocks_but_unknown_low_does_not():
    answers = {c["id"]: {"state": "pass"} for c in cl.load_checks()}
    high = next(c["id"] for c in cl.load_checks() if c["severity"] in ("Critical", "High"))
    low = next(c["id"] for c in cl.load_checks() if c["severity"] == "Low")
    answers[low] = {"state": "unknown"}
    f = write_tree({"a.json": json.dumps(answers)}) / "a.json"
    assert cl.main(["report", str(f)], out=io.StringIO()) == 0
    answers[high] = {"state": "unknown"}
    f = write_tree({"a.json": json.dumps(answers)}) / "a.json"
    assert cl.main(["report", str(f)], out=io.StringIO()) == 3


def test_fail_beats_not_reviewed():
    answers = {"BH-07": {"state": "fail", "note": "race"}}
    f = write_tree({"a.json": json.dumps(answers)}) / "a.json"
    assert cl.main(["report", str(f)], out=io.StringIO()) == 1
