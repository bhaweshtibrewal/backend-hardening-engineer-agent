"""prove.py against an invented app on this machine."""
import contextlib
import importlib.util
import io
import os
import pathlib
import threading
from http.server import ThreadingHTTPServer

P = pathlib.Path(__file__).resolve().parent.parent / "skills" / "backend-hardening-engineer-agent" / "scripts" / "prove.py"
spec = importlib.util.spec_from_file_location("prove", P)
pv = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pv)


def run(*args):
    out, err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        try:
            rc = pv.main([str(a) for a in args])
        except SystemExit as e:
            rc = e.code
    return rc, out.getvalue() + err.getvalue()


@contextlib.contextmanager
def app(post, get=None):
    seen = []

    class H(pv.Shop):
        def do_POST(self):
            self.rfile.read(int(self.headers.get("Content-Length") or 0))
            seen.append(dict(self.headers))
            self.say(*post(len(seen)))

        def do_GET(self):
            self.say(200, get(len(seen)))
    s = ThreadingHTTPServer(("127.0.0.1", 0), H)
    s.daemon_threads = True
    threading.Thread(target=s.serve_forever, daemon=True).start()
    try:
        yield f"http://127.0.0.1:{s.server_port}/x", seen
    finally:
        s.shutdown()
        s.server_close()


def test_demo_two_fail_two_do_not():
    rc, out = run("demo")
    assert rc == 1
    words = [ln.split("  ")[0] for ln in out.splitlines() if ln[:4] in ("FAIL", "PASS", "NOT ")]
    assert words == ["FAIL", "PASS", "FAIL", "NOT SEEN"], out


def test_a_yes_in_the_answer_does_not_hide_two_rows():
    with app(lambda n: (200, {"id": "same"}), lambda n: {"count": n}) as (url, _):
        assert run("twice", url, "--pause", 0)[0] == 0
        rc, out = run("twice", url, "--count-url", url, "--pause", 0)
        assert rc == 1 and "moved by 3" in out, out


def test_no_id_and_nothing_got_in_are_never_a_pass():
    with app(lambda n: (200, {"ok": True})) as (url, _):
        rc, out = run("twice", url, "--pause", 0)
        assert rc == 3 and "CANNOT TELL" in out
    with app(lambda n: (401, {})) as (url, _):
        assert run("twice", url, "--pause", 0)[0] == 2
        assert run("race", url, "--allowed", 1)[0] == 2
        assert run("limit", url, "--n", 3)[0] == 2
    assert run("twice", "http://127.0.0.1:1/x")[0] == 2


def test_limit():
    with app(lambda n: (429 if n > 5 else 200, {})) as (url, _):
        rc, out = run("limit", url)
        assert rc == 0 and "429 at request 6" in out
    with app(lambda n: (200, {})) as (url, _):
        assert run("limit", url, "--n", 8)[0] == 1


def test_race_uses_one_key_each_and_twice_shares_one():
    with app(lambda n: (200 if n == 1 else 409, {})) as (url, seen):
        assert run("race", url, "--allowed", 1, "--n", 6)[0] == 0
        assert len({h["Idempotency-Key"] for h in seen}) == 6
        assert run("race", url, "--allowed", 2, "--n", 6)[0] == 2
    with app(lambda n: (200, {"id": n})) as (url, seen):
        run("twice", url, "--pause", 0)
        assert len({h["Idempotency-Key"] for h in seen}) == 1
        rc, out = run("twice", url, "--no-key")
        assert rc == 1 and "double click" in out and "Idempotency-Key" not in seen[-1]


def test_a_foreign_address_and_bad_input_are_refused_before_anything_is_sent():
    for args in (["twice", "https://shop.example/pay"], ["twice", "https://shop.example/pay", "--i-own", "other.example"], ["twice"], ["twice", "ftp://localhost/x"],
                 ["twice", "http://a:b@localhost/x"], ["race", "http://localhost:1/x"], ["race", "http://localhost:1/x", "--allowed", "10"],
                 ["twice", "http://localhost:1/x", "--data", "amount=1"], ["limit", "http://localhost:1/x", "--n", "9999"], ["twice", "http://localhost:1/x", "--data", ""],
                 ["twice", "http://localhost:1/x", "--count-url", "http://127.0.0.1:2/x"], ["twice", "http://localhost:1/x", "--header-from", "NO_SUCH_VARIABLE"]):
        assert run(*args)[0] == 2, args


def test_the_sign_in_is_sent_and_never_printed():
    os.environ["PROVE_TEST_SIGN_IN"] = "Authorization: Bearer hush-hush"
    try:
        with app(lambda n: (200, {"id": 1, "echo": "hush-hush"})) as (url, seen):
            rc, out = run("twice", url, "--header-from", "PROVE_TEST_SIGN_IN", "--pause", 0)
            assert rc == 0 and seen[0]["Authorization"] == "Bearer hush-hush" and "hush" not in out
    finally:
        del os.environ["PROVE_TEST_SIGN_IN"]


def test_the_id_of_the_customer_is_not_the_id_of_the_payment():
    for answer in (lambda n: {"payment_id": f"pay_{n}", "customer": {"id": "cus_1"}}, lambda n: {"customer_id": "cus_1", "payment": {"id": n}}):
        with app(lambda n: (201, answer(n))) as (url, _):
            rc, out = run("twice", url, "--pause", 0)
            assert rc == 1 and "3 different records" in out, out
    for answer in ({"ok": True, "customer": {"id": "cus_1"}}, {"payment": {"id": 1}, "fee": {"id": 2}}, {"product_id": "p1", "ok": True}, {"a_id": 1, "b_id": 2, "data": {"id": 3}}):
        with app(lambda n: (201, answer)) as (url, _):
            assert run("twice", url, "--pause", 0)[0] == 3, answer
    for answer in ({"id": 7, "customer_id": 1}, {"data": {"id": 7}, "meta": {"page": 1}}, {"charge": {"id": 7}, "customer": {"id": 1}}, {"orderId": 7}, {"user_id": 1, "booking_id": 7}):
        assert pv.record_id(pv.json.dumps(answer)) == "7", answer


def test_answers_that_did_not_come_are_no_proof():
    import time
    for other in (429, 503, 400):
        with app(lambda n: (201, {"id": 1}) if n == 1 else (other, {})) as (url, _):
            rc, out = run("twice", url, "--pause", 0)
            assert rc == 3 and "only 1 of 3 got in" in out, out
    with app(lambda n: (201, {"id": 1}) if n == 1 else (409, {})) as (url, _):  # a clear no is a good answer
        assert run("twice", url, "--pause", 0)[0] == 0

    def slow(n):
        if n > 1:
            time.sleep(0.6)
        return 201, {"id": 1}
    with app(slow, lambda n: {"count": min(n, 1)}) as (url, _):
        assert run("twice", url, "--pause", 0, "--timeout", 0.3)[0] == 3
        assert run("twice", url, "--pause", 0, "--timeout", 0.3, "--count-url", url)[0] in (2, 3)
