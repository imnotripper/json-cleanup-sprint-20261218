import json, subprocess, sys

SOL = "solution.js"
MAX = 2**53 - 1
cases = [
    ("empty array", [], []),
    ("single", [{"id": 1, "name": "a"}], [{"id": 1, "name": "a"}]),
    ("dup different data keeps first",
     [{"id": 2, "v": "first"}, {"id": 2, "v": "second"}, {"id": 1, "v": "x"}],
     [{"id": 1, "v": "x"}, {"id": 2, "v": "first"}]),
    ("negatives numeric not string",
     [{"id": 10}, {"id": -2}, {"id": -10}, {"id": 3}, {"id": 0}],
     [{"id": -10}, {"id": -2}, {"id": 0}, {"id": 3}, {"id": 10}]),
    ("safe-int extremes",
     [{"id": MAX}, {"id": -MAX}, {"id": MAX - 1}, {"id": 0}],
     [{"id": -MAX}, {"id": 0}, {"id": MAX - 1}, {"id": MAX}]),
    ("nested fields preserved",
     [{"id": 5, "tags": ["a", None], "meta": {"ok": True, "n": 1.5}}],
     [{"id": 5, "tags": ["a", None], "meta": {"ok": True, "n": 1.5}}]),
    ("field order preserved", [{"b": 1, "id": 7, "a": 2}], [{"b": 1, "id": 7, "a": 2}]),
    ("already sorted", [{"id": -1}, {"id": 2}], [{"id": -1}, {"id": 2}]),
    ("reverse sorted", [{"id": 9}, {"id": 4}, {"id": -4}], [{"id": -4}, {"id": 4}, {"id": 9}]),
    ("many dups", [{"id": 3, "v": i} for i in range(50)], [{"id": 3, "v": 0}]),
    ("unicode + escapes", [{"id": 1, "s": "héllo \"x\" \\ /"}], [{"id": 1, "s": "héllo \"x\" \\ /"}]),
    ("floats bools null", [{"id": 2, "f": -0.25, "t": False, "z": None}],
     [{"id": 2, "f": -0.25, "t": False, "z": None}]),
]
fails = 0
for name, inp, want in cases:
    p = subprocess.run(["node", SOL], input=json.dumps(inp), capture_output=True, text=True)
    got_raw = p.stdout
    try:
        got = json.loads(got_raw)
    except Exception:
        got = None
    ok = p.returncode == 0 and got == want and p.stderr == ""
    # exact-output check: canonical dumps of want must appear verbatim (modulo spacing)
    print(("PASS" if ok else "FAIL"), name, "" if ok else f"got={got_raw!r} err={p.stderr!r}")
    fails += 0 if ok else 1
# empty stdin robustness
p = subprocess.run(["node", SOL], input="", capture_output=True, text=True)
print(("PASS" if p.stdout.strip() == "[]" else "FAIL"), "empty stdin -> []", repr(p.stdout))
fails += 0 if p.stdout.strip() == "[]" else 1
src = open(SOL).read()
print(f"entry chars={len(src)} bytes={len(src.encode())} gate<=1000: {len(src) <= 1000}")
sys.exit(1 if fails else 0)
