#!/usr/bin/env python3
"""
reanalyze_cfgcd.py

Re-analysis of the released outputs of CFG-CD (Muendler, Dekoninck, Vechev, 2025,
"Constrained Decoding of Diffusion LLMs with Context-Free Grammars", arXiv 2508.10111)
for the Section 9.5 experiment.

Question
  When a grammar constraint pushes grammar validity to ~100%, how much of that turns into
  (a) programs a real compiler accepts and (b) programs that pass the tests?
  Does the answer change with the denoising-step budget?

Why this is needed
  In CFG-CD (and LAVE, which reuses CFG-CD's checker), "syntactic correctness" means
  "accepted by the same hand-written C++ grammar the decoder is constrained with".
  The compile result is computed by their checker and then discarded. This script
  measures compile success independently with g++ and pairs every constrained output
  with the unconstrained output for the same problem and seed.

Input
  The unzipped results.zip linked from https://github.com/eth-sri/constrained-diffusion
  (files named like
   THUDM_humaneval-x_cpp_<model>_s=<seed>_t=0.2_gs=0_sz=<steps>_synth_nc.compiled.jsonl).

Conditions (same names as the paper)
  van        unconstrained decoding                         (..._nc.compiled.jsonl)
  con_minus  constrained decoding, aborted runs left as-is  (..._c.compiled.jsonl)
  con        constrained decoding + sampled valid completion (..._c.compiled.jsonl merged
             with ..._c.autocompleted.compiled.jsonl, exactly as eval/figures/util.py does)

Usage
  python3 reanalyze_cfgcd.py --selftest
  python3 reanalyze_cfgcd.py --results results/ --out out/ --dry-run
  python3 reanalyze_cfgcd.py --results results/ --out out/ --workers 6
  python3 reanalyze_cfgcd.py --results results/ --out out_headers/ --workers 6 --all-headers
  python3 reanalyze_cfgcd.py --results results/ --out out/ --workers 6 --run   (re-runs tests;
                                                                                use a VM or container)
Requires: Python 3.10+, GCC g++ with C++17, and the Boost headers, because HumanEval-X
problems CPP/22 and CPP/137 include <boost/any.hpp> (Fedora: sudo dnf install gcc-c++ boost-devel).
numpy is optional (only speeds up the bootstrap).
"""

import argparse
import concurrent.futures as cf
import csv
import hashlib
import json
import os
import random
import re
import subprocess
import sys
import tempfile
from collections import defaultdict
from math import comb
from pathlib import Path

try:
    import numpy as np
except ImportError:  # the script still works without numpy
    np = None

# ---------------------------------------------------------------------------
# Values reported in the paper, used only for the Stage 1 reproduction check.
# Transcribed from CFG-CD Table 2 (C++ columns, 32 steps) and Table 5 (Dream 7B,
# C++ columns). VERIFY EVERY NUMBER AGAINST THE PDF before trusting the comparison.
# Format: (model, steps, condition) -> (grammar-valid %, functional %)
# ---------------------------------------------------------------------------
PAPER = {
    ("Dream-org_Dream-v0-Instruct-7B", 32, "van"): (40.5, 6.6),
    ("Dream-org_Dream-v0-Instruct-7B", 32, "con_minus"): (58.7, 8.8),
    ("Dream-org_Dream-v0-Instruct-7B", 32, "con"): (99.4, 9.5),
    ("Dream-org_Dream-Coder-v0-Instruct-7B", 32, "van"): (11.0, 3.7),
    ("Dream-org_Dream-Coder-v0-Instruct-7B", 32, "con_minus"): (19.0, 4.9),
    ("Dream-org_Dream-Coder-v0-Instruct-7B", 32, "con"): (99.2, 5.2),
    ("GSAI-ML_LLaDA-8B-Instruct", 32, "van"): (13.3, 3.8),
    ("GSAI-ML_LLaDA-8B-Instruct", 32, "con_minus"): (36.1, 5.0),
    ("GSAI-ML_LLaDA-8B-Instruct", 32, "con"): (99.7, 5.3),
    ("apple_DiffuCoder-7B-Instruct", 32, "van"): (39.2, 12.5),
    ("apple_DiffuCoder-7B-Instruct", 32, "con_minus"): (54.7, 13.7),
    ("apple_DiffuCoder-7B-Instruct", 32, "con"): (99.7, 14.8),
    # Table 5, Dream 7B step ablation
    ("Dream-org_Dream-v0-Instruct-7B", 16, "van"): (8.1, 1.4),
    ("Dream-org_Dream-v0-Instruct-7B", 16, "con_minus"): (20.3, 2.7),
    ("Dream-org_Dream-v0-Instruct-7B", 16, "con"): (99.2, 4.9),
    ("Dream-org_Dream-v0-Instruct-7B", 64, "van"): (60.1, 21.0),
    ("Dream-org_Dream-v0-Instruct-7B", 64, "con_minus"): (74.7, 21.8),
    ("Dream-org_Dream-v0-Instruct-7B", 64, "con"): (99.8, 22.4),
    ("Dream-org_Dream-v0-Instruct-7B", 128, "van"): (81.1, 24.5),
    ("Dream-org_Dream-v0-Instruct-7B", 128, "con_minus"): (90.7, 23.9),
    ("Dream-org_Dream-v0-Instruct-7B", 128, "con"): (100.0, 24.1),
    ("Dream-org_Dream-v0-Instruct-7B", 256, "van"): (98.2, 34.1),
    ("Dream-org_Dream-v0-Instruct-7B", 256, "con_minus"): (98.2, 34.1),
    ("Dream-org_Dream-v0-Instruct-7B", 256, "con"): (100.0, 34.8),
}

CONDITIONS = ("van", "con_minus", "con")

NAME_RE = re.compile(
    r"^(?P<dataset>[^/]*humaneval-x_cpp)_(?P<model>.+?)_s=(?P<seed>\d+)_t=(?P<temp>[0-9.]+)"
    r"_gs=(?P<gs>\d+)_sz=(?P<steps>\d+)_synth_nc\.compiled\.jsonl$"
)

# First matching rule wins. These map g++ messages onto the levels of the
# Section 9.1 constraint hierarchy, so the result can be cross-referenced.
ERROR_RULES = [
    ("include", re.compile(r"No such file or directory")),  # missing header, usually an environment problem
    ("link", re.compile(r"undefined reference|ld returned")),
    ("syntax", re.compile(r"expected|stray|missing terminating|unterminated|at end of input")),
    ("scope", re.compile(r"was not declared|has not been declared|is not a member of|"
                         r"does not name a type|not declared in this scope|undeclared")),
    ("type", re.compile(r"cannot convert|invalid conversion|could not convert|no match for|"
                        r"no matching function|invalid operands|incompatible types|"
                        r"conversion from|request for member|cannot bind|invalid initialization|"
                        r"lvalue required|return-statement with|invalid types|subscripted value|"
                        r"base operand|too many arguments|too few arguments|invalid use of")),
    ("redefinition", re.compile(r"redefinition of|conflicting declaration|redeclared|ambiguating")),
]


# ---------------------------------------------------------------------------
# Loading
# ---------------------------------------------------------------------------
def load_jsonl(path):
    """Return {instance_id: record}. Malformed lines are counted, not fatal."""
    recs, bad = {}, 0
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            try:
                r = json.loads(line)
                recs[r["instance_id"]] = r
            except (json.JSONDecodeError, KeyError):
                bad += 1
    return recs, bad


def discover(results_dir):
    """Find every (model, steps, seed) with a vanilla file and its constrained partners."""
    runs = {}
    for p in sorted(Path(results_dir).rglob("*_synth_nc.compiled.jsonl")):
        m = NAME_RE.match(p.name)
        if not m:
            continue
        key = (m["model"], int(m["steps"]), int(m["seed"]))
        c = p.with_name(p.name.replace("_nc.compiled.jsonl", "_c.compiled.jsonl"))
        auto = p.with_name(p.name.replace("_nc.compiled.jsonl", "_c.autocompleted.compiled.jsonl"))
        runs[key] = {"van": p, "c": c if c.exists() else None, "auto": auto if auto.exists() else None,
                     "temp": m["temp"]}
    return runs


def assemble(paths):
    """Build the three conditions for one run, keeping only problems present in all of them."""
    van, bad_v = load_jsonl(paths["van"])
    out = {"van": van}
    bad = bad_v
    if paths["c"]:
        cm, bad_c = load_jsonl(paths["c"])
        bad += bad_c
        out["con_minus"] = cm
        con = {}
        auto = load_jsonl(paths["auto"])[0] if paths["auto"] else {}
        for iid, r in cm.items():
            a = auto.get(iid)
            # Same rule as eval/figures/util.py: a "skipped" line means no completion was sampled.
            con[iid] = r if (a is None or "skipped" in a) else a
        out["con"] = con
    common = set.intersection(*(set(d) for d in out.values()))
    return {k: {i: v[i] for i in common} for k, v in out.items()}, bad


# ---------------------------------------------------------------------------
# Compiling (and optionally running)
# ---------------------------------------------------------------------------
def _limits():
    # Applied to the child process only (Linux). Keeps a runaway program from eating the machine.
    import resource
    resource.setrlimit(resource.RLIMIT_AS, (2 << 30, 2 << 30))
    resource.setrlimit(resource.RLIMIT_FSIZE, (50 << 20, 50 << 20))


def categorize(first_error):
    if not first_error:
        return "none"
    for name, rx in ERROR_RULES:
        if rx.search(first_error):
            return name
    return "other"


def compile_one(code, run=False, compile_timeout=60, run_timeout=10):
    """Compile the full program (solution + benchmark tests) exactly as g++ -std=c++17 would."""
    res = {"compiles": False, "first_error": "", "category": "", "run": ""}
    with tempfile.TemporaryDirectory() as d:
        src, exe = os.path.join(d, "p.cpp"), os.path.join(d, "p.out")
        with open(src, "w", encoding="utf-8") as f:
            f.write(code or "")
        cp = None
        for _attempt in range(3):
            try:
                cp = subprocess.run(["g++", "-std=c++17", "-w", "-fmax-errors=3", src, "-o", exe],
                                    capture_output=True, text=True, timeout=compile_timeout)
            except subprocess.TimeoutExpired:
                cp = None
                continue
            # A real compile error always prints "error:". A nonzero exit without one (for example
            # g++ killed for lack of memory) is a machine problem, not a verdict on the program.
            real_error = " error: " in cp.stderr or "undefined reference" in cp.stderr
            if cp.returncode == 0 or real_error:
                break
        if cp is None or (cp.returncode != 0 and not (" error: " in cp.stderr or
                                                       "undefined reference" in cp.stderr)):
            res.update(first_error="g++ failed without a compiler error (memory or timeout?)",
                       category="infra")
            return res
        if cp.returncode != 0:
            lines = cp.stderr.splitlines()
            err = next((l for l in lines if "error: " in l or "undefined reference" in l),
                       lines[0] if lines else "")
            err = re.sub(r"^.*?p\.cpp:\d+:\d+: (fatal )?error: ", "", err)
            res.update(first_error=err.strip()[:300], category=categorize(err))
            return res
        res["compiles"] = True
        if run:
            try:
                rp = subprocess.run([exe], capture_output=True, text=True, timeout=run_timeout,
                                    preexec_fn=_limits if sys.platform.startswith("linux") else None)
                res["run"] = "pass" if rp.returncode == 0 else "fail"
            except subprocess.TimeoutExpired:
                res["run"] = "timeout"
    return res


def compile_all(programs, workers, run, cache_path):
    """programs: {sha1: code}. Results are cached on disk so an interrupted run can resume."""
    cache = {}
    if cache_path.exists():
        for line in cache_path.open(encoding="utf-8"):
            try:
                r = json.loads(line)
                if run and not r.get("run") and r.get("compiles"):
                    continue  # compiled earlier without running; redo with --run
                cache[r["sha"]] = r
            except json.JSONDecodeError:
                pass
    todo = {h: c for h, c in programs.items() if h not in cache}
    print(f"[compile] {len(programs)} unique programs, {len(cache)} cached, {len(todo)} to compile")
    done = 0
    with cache_path.open("a", encoding="utf-8") as fout, cf.ProcessPoolExecutor(workers) as ex:
        futs = {ex.submit(compile_one, code, run): h for h, code in todo.items()}
        for fut in cf.as_completed(futs):
            h = futs[fut]
            r = fut.result()
            r["sha"] = h
            cache[h] = r
            if r["category"] != "infra":  # infra failures are retried on the next run, never cached
                fout.write(json.dumps(r) + "\n")
            done += 1
            if done % 250 == 0 or done == len(todo):
                print(f"[compile] {done}/{len(todo)}", flush=True)
    return cache


def sha(code):
    return hashlib.sha1((code or "").encode("utf-8")).hexdigest()


# ---------------------------------------------------------------------------
# Statistics
# ---------------------------------------------------------------------------
def mcnemar_exact(b, c):
    """Two-sided exact McNemar test: b = improvements, c = regressions."""
    n = b + c
    if n == 0:
        return 1.0
    k = min(b, c)
    return min(1.0, 2 * sum(comb(n, i) for i in range(k + 1)) / 2 ** n)


def bootstrap_ci(diffs, reps=10000, seed=12345):
    """Percentile CI for the mean of per-problem differences (problems are the resampling unit)."""
    n = len(diffs)
    if n == 0:
        return (float("nan"),) * 3
    mean = sum(diffs) / n
    if np is not None:
        rng = np.random.default_rng(seed)
        arr = np.asarray(diffs, dtype=float)
        boots = arr[rng.integers(0, n, size=(reps, n))].mean(axis=1)
        lo, hi = np.percentile(boots, [2.5, 97.5])
        return mean, float(lo), float(hi)
    rng = random.Random(seed)
    boots = sorted(sum(diffs[rng.randrange(n)] for _ in range(n)) / n for _ in range(reps))
    return mean, boots[int(0.025 * reps)], boots[int(0.975 * reps) - 1]


def pct(x, n):
    return 100.0 * x / n if n else float("nan")


# ---------------------------------------------------------------------------
# Self-test: checks that g++ works and the error categories behave
# ---------------------------------------------------------------------------
def selftest():
    ok = "#include<vector>\nusing namespace std;\nint f(int a){return a+1;}\nint main(){return f(1)==2?0:1;}\n"
    scope = "int f(int a){return a+b;}\nint main(){return 0;}\n"
    typ = "#include<string>\nint f(){int x = std::string(\"a\"); return x;}\nint main(){return 0;}\n"
    syn = "int f(int a){return a+1}\nint main(){return 0;}\n"
    boost = "#include<boost/any.hpp>\nint main(){boost::any a = 1; return 0;}\n"
    cases = [(boost, True, "none"), (ok, True, "none"), (scope, False, "scope"), (typ, False, "type"), (syn, False, "syntax")]
    good = True
    for code, want_ok, want_cat in cases:
        r = compile_one(code, run=True)
        cat = r["category"] or "none"
        status = "OK " if (r["compiles"] == want_ok and cat == want_cat) else "BAD"
        good &= status == "OK "
        print(f"  [{status}] compiles={r['compiles']} category={cat} run={r['run']} :: {r['first_error'][:70]}")
    print("Self-test passed." if good else
          "Self-test FAILED. Check g++ and the Boost headers (the first case needs boost-devel).")
    return good


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------
def write_csv(path, rows):
    if not rows:
        return
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)


def md_table(rows, cols):
    head = "| " + " | ".join(cols) + " |\n|" + "---|" * len(cols) + "\n"
    return head + "".join("| " + " | ".join(str(r[c]) for c in cols) + " |\n" for r in rows)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--results", type=Path, help="folder with the unzipped CFG-CD results")
    ap.add_argument("--out", type=Path, default=Path("out"))
    ap.add_argument("--workers", type=int, default=max(1, (os.cpu_count() or 2) - 1))
    ap.add_argument("--run", action="store_true", help="also run the compiled tests (use a VM/container)")
    ap.add_argument("--dry-run", action="store_true", help="only discovery + reproduction check, no g++")
    ap.add_argument("--selftest", action="store_true")
    ap.add_argument("--examples", type=int, default=30, help="grammar-valid-but-not-compiling examples to dump")
    ap.add_argument("--all-headers", action="store_true",
                    help="sensitivity check: prepend #include <bits/stdc++.h> to every program, so missing "
                         "#include lines can no longer cause a compile failure (use a separate --out folder)")
    a = ap.parse_args()
    prelude = "#include <bits/stdc++.h>\n" if a.all_headers else ""

    def prog(r):
        return prelude + (r.get("extracted") or "")

    if a.selftest:
        sys.exit(0 if selftest() else 1)
    if not a.results:
        ap.error("--results is required (or use --selftest)")
    a.out.mkdir(parents=True, exist_ok=True)

    # ---- discovery -------------------------------------------------------
    runs = discover(a.results)
    if not runs:
        sys.exit(f"No *_synth_nc.compiled.jsonl files for humaneval-x_cpp found under {a.results}")
    data, disc_rows = {}, []
    for key, paths in sorted(runs.items()):
        conds, bad = assemble(paths)
        data[key] = conds
        disc_rows.append({"model": key[0], "steps": key[1], "seed": key[2], "temp": paths["temp"],
                          "problems_paired": len(conds["van"]),
                          "has_constrained": bool(paths["c"]), "has_autocompleted": bool(paths["auto"]),
                          "malformed_lines": bad})
    write_csv(a.out / "discovery.csv", disc_rows)
    print(f"[discovery] {len(runs)} runs (model x steps x seed). See {a.out/'discovery.csv'}")

    groups = defaultdict(list)  # (model, steps) -> [seeds]
    for (model, steps, seed) in data:
        groups[(model, steps)].append(seed)

    # ---- Stage 1: reproduction check (released labels only) --------------
    repro = []
    for (model, steps), seeds in sorted(groups.items()):
        for cond in CONDITIONS:
            per_seed = [data[(model, steps, s)].get(cond) for s in seeds]
            per_seed = [d for d in per_seed if d]
            if not per_seed:
                continue
            g = sum(pct(sum(bool(r.get("syntax_ok")) for r in d.values()), len(d)) for d in per_seed) / len(per_seed)
            t = sum(pct(sum(bool(r.get("passed_tests")) for r in d.values()), len(d)) for d in per_seed) / len(per_seed)
            pg, pt = PAPER.get((model, steps, cond), (None, None))
            repro.append({"model": model, "steps": steps, "condition": cond, "seeds": len(per_seed),
                          "grammar_pct": round(g, 1), "paper_grammar": pg,
                          "grammar_diff": None if pg is None else round(g - pg, 1),
                          "pass_pct": round(t, 1), "paper_pass": pt,
                          "pass_diff": None if pt is None else round(t - pt, 1)})
    write_csv(a.out / "reproduction_check.csv", repro)
    off = [r for r in repro if r["grammar_diff"] is not None and
           (abs(r["grammar_diff"]) > 0.5 or abs(r["pass_diff"]) > 0.5)]
    print(f"[stage 1] {len(repro)} cells recomputed, {len(off)} differ from the paper by more than 0.5 pp")
    if a.dry_run:
        print("Dry run finished. Open reproduction_check.csv before going further.")
        return

    # ---- Stage 2: compile every unique program ---------------------------
    programs = {}
    for conds in data.values():
        for d in conds.values():
            for r in d.values():
                programs[sha(prog(r))] = prog(r)
    cache = compile_all(programs, a.workers, a.run, a.out / "compile_cache.jsonl")

    per_instance = []
    for (model, steps, seed), conds in sorted(data.items()):
        for cond, d in conds.items():
            for iid, r in sorted(d.items()):
                c = cache[sha(prog(r))]
                per_instance.append({
                    "model": model, "steps": steps, "seed": seed, "condition": cond, "instance_id": iid,
                    "grammar_ok": bool(r.get("syntax_ok")), "compiles": c["compiles"],
                    "passed_released": bool(r.get("passed_tests")),
                    "passed_rerun": c.get("run", "") if a.run else "",
                    "error_category": c["category"], "first_error": c["first_error"],
                })
    write_csv(a.out / "per_instance.csv", per_instance)
    idx = {(p["model"], p["steps"], p["seed"], p["condition"], p["instance_id"]): p for p in per_instance}
    passed = (lambda p: p["passed_rerun"] == "pass") if a.run else (lambda p: p["passed_released"])

    # Validity check: the released label says "passed" but our g++ could not compile it.
    mismatch = sum(1 for p in per_instance if p["passed_released"] and not p["compiles"])
    rerun_mismatch = sum(1 for p in per_instance if a.run and p["passed_released"] != (p["passed_rerun"] == "pass"))
    infra = sum(1 for p in per_instance if p["error_category"] == "infra")

    # ---- by condition: grammar vs compile vs pass, and the 2x2 -----------
    by_cond, cross, cats = [], [], []
    for (model, steps), seeds in sorted(groups.items()):
        for cond in CONDITIONS:
            rows = [p for p in per_instance if p["model"] == model and p["steps"] == steps and p["condition"] == cond]
            if not rows:
                continue
            n = len(rows)
            g = sum(p["grammar_ok"] for p in rows)
            cc = sum(p["compiles"] for p in rows)
            t = sum(passed(p) for p in rows)
            by_cond.append({"model": model, "steps": steps, "condition": cond, "n_outputs": n,
                            "grammar_pct": round(pct(g, n), 1), "compiles_pct": round(pct(cc, n), 1),
                            "pass_pct": round(pct(t, n), 1),
                            "compiles_given_grammar_pct": round(pct(sum(p["compiles"] for p in rows if p["grammar_ok"]), g), 1),
                            "pass_given_compiles_pct": round(pct(sum(passed(p) for p in rows if p["compiles"]), cc), 1)})
            cross.append({"model": model, "steps": steps, "condition": cond,
                          "grammar_ok_and_compiles": sum(p["grammar_ok"] and p["compiles"] for p in rows),
                          "grammar_ok_not_compiles": sum(p["grammar_ok"] and not p["compiles"] for p in rows),
                          "grammar_bad_but_compiles": sum((not p["grammar_ok"]) and p["compiles"] for p in rows),
                          "grammar_bad_not_compiles": sum((not p["grammar_ok"]) and not p["compiles"] for p in rows)})
            gvnc = [p for p in rows if p["grammar_ok"] and not p["compiles"]]
            row = {"model": model, "steps": steps, "condition": cond, "grammar_ok_not_compiles": len(gvnc)}
            for name in [r[0] for r in ERROR_RULES] + ["other", "timeout"]:
                row[name] = sum(p["error_category"] == name for p in gvnc)
            cats.append(row)
    write_csv(a.out / "by_condition.csv", by_cond)
    write_csv(a.out / "crosstab_grammar_vs_compiler.csv", cross)
    write_csv(a.out / "error_categories_grammar_ok_not_compiling.csv", cats)

    # ---- Stage 3: paired flips and bootstrap effects ----------------------
    flips, effects = [], []
    for (model, steps), seeds in sorted(groups.items()):
        for cond in ("con_minus", "con"):
            if not all(cond in data[(model, steps, s)] for s in seeds):
                continue
            per_problem = defaultdict(lambda: defaultdict(list))
            for s in sorted(seeds):
                imp = reg = cimp = creg = 0
                for iid in data[(model, steps, s)]["van"]:
                    v = idx[(model, steps, s, "van", iid)]
                    c = idx[(model, steps, s, cond, iid)]
                    imp += (not passed(v)) and passed(c)
                    reg += passed(v) and (not passed(c))
                    cimp += (not v["compiles"]) and c["compiles"]
                    creg += v["compiles"] and (not c["compiles"])
                    for metric, fn in (("grammar", lambda p: p["grammar_ok"]),
                                       ("compiles", lambda p: p["compiles"]), ("pass", passed)):
                        per_problem[metric][iid].append(float(fn(c)) - float(fn(v)))
                flips.append({"model": model, "steps": steps, "seed": s, "comparison": f"van->{cond}",
                              "pass_improved": imp, "pass_regressed": reg, "pass_net": imp - reg,
                              "pass_mcnemar_p": round(mcnemar_exact(imp, reg), 4),
                              "compile_improved": cimp, "compile_regressed": creg,
                              "compile_mcnemar_p": round(mcnemar_exact(cimp, creg), 4)})
            for metric in ("grammar", "compiles", "pass"):
                diffs = [sum(v) / len(v) for v in per_problem[metric].values()]
                m, lo, hi = bootstrap_ci(diffs)
                effects.append({"model": model, "steps": steps, "comparison": f"van->{cond}",
                                "metric": metric, "problems": len(diffs), "seeds": len(seeds),
                                "delta_pp": round(100 * m, 1), "ci95_low_pp": round(100 * lo, 1),
                                "ci95_high_pp": round(100 * hi, 1)})
    write_csv(a.out / "paired_flips.csv", flips)
    write_csv(a.out / "effects_bootstrap.csv", effects)

    # ---- examples for reading by hand ---------------------------------------
    rng = random.Random(0)
    pool = [p for p in per_instance if p["condition"] == "con" and p["grammar_ok"] and not p["compiles"]]
    rng.shuffle(pool)
    with open(a.out / "examples_grammar_valid_not_compiling.md", "w", encoding="utf-8") as f:
        f.write("# Grammar-valid constrained outputs that g++ rejects\n\n"
                "Classify each one yourself before looking at the `category` column.\n\n")
        for p in pool[: a.examples]:
            code = data[(p["model"], p["steps"], p["seed"])]["con"][p["instance_id"]].get("extracted") or ""
            f.write(f"## {p['model']} | steps={p['steps']} | seed={p['seed']} | {p['instance_id']}\n\n"
                    f"First error: `{p['first_error']}`  \nAuto category: {p['error_category']}\n\n"
                    f"```cpp\n{code.split('#undef NDEBUG')[0].strip()}\n```\n\n")

    # ---- summary ----------------------------------------------------------
    with open(a.out / "summary.md", "w", encoding="utf-8") as f:
        f.write("# CFG-CD released outputs: grammar validity vs compile success vs tests\n\n")
        f.write(f"Pass labels: {'re-run by this script' if a.run else 'released by CFG-CD'}.\n")
        f.write(f"All standard headers prepended: {'yes (sensitivity check)' if a.all_headers else 'no'}.\n\n")
        f.write(f"Validity check: {mismatch} outputs are labelled 'passed' by CFG-CD but did not compile here "
                f"(should be 0; if not, your compiler setup differs from theirs).\n")
        f.write(f"Machine failures: {infra} outputs where g++ died without a compiler error "
                f"(should be 0; if not, rerun with fewer --workers, they will be retried).\n")
        if a.run:
            f.write(f"Re-run check: {rerun_mismatch} outputs where the re-run pass/fail differs from the released label.\n")
        f.write("\n## Stage 1: reproduction of the paper's numbers\n\n")
        f.write(md_table(repro, ["model", "steps", "condition", "grammar_pct", "paper_grammar",
                                 "pass_pct", "paper_pass"]))
        f.write("\n## Grammar-valid vs compiles vs passes (all seeds pooled)\n\n")
        f.write(md_table(by_cond, ["model", "steps", "condition", "grammar_pct", "compiles_pct",
                                   "pass_pct", "compiles_given_grammar_pct"]))
        f.write("\n## Grammar vs compiler (counts)\n\n")
        f.write(md_table(cross, ["model", "steps", "condition", "grammar_ok_and_compiles",
                                 "grammar_ok_not_compiles", "grammar_bad_but_compiles",
                                 "grammar_bad_not_compiles"]))
        f.write("\n## Why grammar-valid programs fail to compile\n\n")
        f.write(md_table(cats, ["model", "steps", "condition", "grammar_ok_not_compiles"] +
                         [r[0] for r in ERROR_RULES] + ["other"]))
        f.write("\n## Effect of the constraint, constrained minus unconstrained (pp, 95% bootstrap CI over problems)\n\n")
        f.write(md_table(effects, ["model", "steps", "comparison", "metric", "delta_pp",
                                   "ci95_low_pp", "ci95_high_pp"]))
        f.write("\n## Paired flips per seed (exact McNemar)\n\n")
        f.write(md_table(flips, ["model", "steps", "seed", "comparison", "pass_improved", "pass_regressed",
                                 "pass_mcnemar_p", "compile_improved", "compile_regressed"]))
    print(f"[done] {a.out/'summary.md'}  (validity check: {mismatch} passed-but-not-compiling, "
          f"{infra} machine failures)")


if __name__ == "__main__":
    main()
