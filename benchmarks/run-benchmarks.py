#!/usr/bin/env python3
"""Benchmark NEXA v1.1 against Python on the same workloads.

Builds the NEXA demo programs once with `nexa build --release`, then times
the built binaries against equivalent Python programs. Best of 5 runs each,
full process time (including interpreter/startup). Every number printed here
was measured by this script on this machine — nothing is copied from the docs.

Usage: python3 run-benchmarks.py
Env:   NEXA_BIN=/path/to/nexa  (default: the v1.1.0 release binary)
"""

import os
import shutil
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
DEMO = os.path.dirname(HERE)
NEXA = os.environ.get(
    "NEXA_BIN",
    "/home/hatch/workspace/nexa-work/nexa/target/release/nexa",
)
PYTHON = sys.executable
RUNS = 5


def run(cmd, cwd=None, env=None):
    return subprocess.run(
        cmd, cwd=cwd, env=env, capture_output=True, text=True, timeout=120
    )


def best_time(cmd, cwd=None, env=None):
    best = None
    for _ in range(RUNS):
        start = time.perf_counter()
        r = run(cmd, cwd=cwd, env=env)
        elapsed = time.perf_counter() - start
        assert r.returncode == 0, f"{cmd} failed:\n{r.stdout}\n{r.stderr}"
        best = elapsed if best is None else min(best, elapsed)
    return best * 1000.0  # ms


def norm_lines(text):
    """Compare outputs numerically: '4' and '4.0' are the same value."""
    out = []
    for line in text.strip().splitlines():
        line = line.strip()
        try:
            out.append(float(line))
        except ValueError:
            out.append(line)
    return out


def build_demo(name):
    """Build a demo project in place; return the release binary path."""
    d = os.path.join(DEMO, name)
    r = run([NEXA, "build", "--release"], cwd=d)
    assert r.returncode == 0, f"build failed for {name}:\n{r.stdout}\n{r.stderr}"
    proj = name.split("-", 1)[1].replace("-", "_")
    binary = os.path.join(d, "build", "release", proj)
    assert os.path.isfile(binary), f"binary not found: {binary}"
    return d, binary


def build_standalone(src_nexa, name):
    """Build a single .nexa file as a throwaway project; return (dir, binary)."""
    d = tempfile.mkdtemp(prefix=f"nexa-bench-{name}-")
    os.makedirs(os.path.join(d, "src"))
    shutil.copy(src_nexa, os.path.join(d, "src", "main.nexa"))
    with open(os.path.join(d, "nexa.toml"), "w") as f:
        f.write(
            '[project]\nname = "%s"\nversion = "1.0.0"\n'
            'description = "benchmark"\nauthors = []\n\n'
            '[language]\nversion = "1.1"\n\n'
            '[build]\nentry = "src/main.nexa"\ntarget = "native"\n'
            'optimization = "release"\noutput = "build"\n\n'
            "[dependencies]\n\n[dev-dependencies]\n" % name
        )
    r = run([NEXA, "build", "--release"], cwd=d)
    assert r.returncode == 0, f"build failed for {name}:\n{r.stdout}\n{r.stderr}"
    binary = os.path.join(d, "build", "release", name)
    assert os.path.isfile(binary), f"binary not found: {binary}"
    return d, binary


def main():
    cases = [
        # (label, nexa demo dir, python script)
        ("fib(30), recursive", "02-fibonacci", "fib.py"),
        ("array sum + sort", "03-arrays", "arrays.py"),
        ("struct step", "04-structs", "structs.py"),
    ]
    micros = [
        # (label, nexa file, python script)
        ("float loop (10M iters)", "float-loop.nexa", "float-loop.py"),
        ("string build (10k appends)", "string-build.nexa", "string-build.py"),
    ]

    rows = []
    for label, demo, py in cases:
        d, binary = build_demo(demo)
        try:
            nexa_out = run([binary]).stdout
            py_out = run([PYTHON, os.path.join(HERE, "programs", py)]).stdout
            assert norm_lines(nexa_out) == norm_lines(py_out), (
                f"output mismatch for {label}:\nNEXA:\n{nexa_out}\nPython:\n{py_out}"
            )
            t_nexa = best_time([binary])
            t_py = best_time([PYTHON, os.path.join(HERE, "programs", py)])
            rows.append((label, t_nexa, t_py))
            print(f"{label}: NEXA {t_nexa:.1f} ms, Python {t_py:.1f} ms  [outputs match]")
        finally:
            shutil.rmtree(os.path.join(d, "build"), ignore_errors=True)

    for label, nexa_file, py in micros:
        d, binary = build_standalone(
            os.path.join(HERE, "programs", nexa_file), nexa_file[:-5].replace("-", "_")
        )
        try:
            nexa_out = run([binary]).stdout
            py_out = run([PYTHON, os.path.join(HERE, "programs", py)]).stdout
            assert norm_lines(nexa_out) == norm_lines(py_out), (
                f"output mismatch for {label}:\nNEXA:\n{nexa_out}\nPython:\n{py_out}"
            )
            t_nexa = best_time([binary])
            t_py = best_time([PYTHON, os.path.join(HERE, "programs", py)])
            rows.append((label, t_nexa, t_py))
            print(f"{label}: NEXA {t_nexa:.1f} ms, Python {t_py:.1f} ms  [outputs match]")
        finally:
            shutil.rmtree(d, ignore_errors=True)

    # Build time: `nexa build --release` for fib, best of 3, clean between runs.
    fib_dir = os.path.join(DEMO, "02-fibonacci")
    build_times = []
    for _ in range(3):
        shutil.rmtree(os.path.join(fib_dir, "build"), ignore_errors=True)
        start = time.perf_counter()
        r = run([NEXA, "build", "--release"], cwd=fib_dir)
        assert r.returncode == 0, r.stderr
        build_times.append((time.perf_counter() - start) * 1000.0)
    shutil.rmtree(os.path.join(fib_dir, "build"), ignore_errors=True)
    build_ms = min(build_times)

    print()
    print("| Benchmark | NEXA | Python | NEXA faster by |")
    print("|-----------|------|--------|----------------|")
    for label, t_nexa, t_py in rows:
        print(f"| {label} | {t_nexa:.1f} ms | {t_py:.1f} ms | {t_py / t_nexa:.1f}x |")
    print()
    print(f"Build time (fib, `nexa build --release`, best of 3): {build_ms:.1f} ms")
    print(f"Measured on this machine with nexa 1.1.0, best of {RUNS} runs each.")


if __name__ == "__main__":
    main()
