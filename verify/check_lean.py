"""Check a Lean certificate with the Lean kernel and report the axioms its theorems use.
Finds `lean` from $LEAN, then PATH, then ~/.elan. Passes only if Lean exits cleanly, prints no error, and every
`#print axioms` line names nothing beyond propext, Quot.sound and Classical.choice.
usage: python verify/check_lean.py verify/lean/Nontheorems/Wowii425e.lean"""
import glob, os, re, shutil, subprocess, sys

def find_lean():
    if os.environ.get("LEAN"): return os.environ["LEAN"]
    p = shutil.which("lean")
    if p: return p
    home = os.path.expanduser("~")
    for pat in (f"{home}/.elan/bin/lean*", f"{home}/.elan/toolchains/*v4.32.2*/bin/lean*"):
        c = sorted(glob.glob(pat))
        if c: return c[0]
    sys.exit("lean not found: set LEAN or install elan")

f = sys.argv[1]
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "lean")   # holds lean-toolchain, read by elan
p = subprocess.run([find_lean(), os.path.relpath(os.path.abspath(f), root)], cwd=root, capture_output=True, text=True,
                   timeout=1200, encoding="utf8", errors="replace")
out = p.stdout + p.stderr
print(out.strip())
assert p.returncode == 0 and "error" not in out.lower(), "Lean reported an error"
ax = re.findall(r"depends on axioms: \[([^\]]*)\]", out)
assert ax, "no #print axioms output"
allowed = {"propext", "Quot.sound", "Classical.choice"}
for a in ax:
    used = {x.strip() for x in a.split(",")}
    assert used <= allowed, f"unexpected axioms {used - allowed}"
print(f"{f}: checked by the Lean kernel; axioms {sorted(set().union(*({x.strip() for x in a.split(',')} for a in ax)))}")
