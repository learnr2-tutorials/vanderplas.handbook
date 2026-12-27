#!/usr/bin/env python3
"""Fast, comprehensive validator for a single tutorial in vanderplas.handbook.

Usage:
  /opt/venv/bin/python3 /workspaces/vanderplas.handbook/tools/check_one.py <slug> <notebook_filename>
"""
import os
import re
import subprocess
import sys
import tempfile
import time

slug = sys.argv[1]
nb_name = sys.argv[2]

pkg_root = "/workspaces/vanderplas.handbook"
tut_dir = os.path.join(pkg_root, "inst", "tutorials", slug)
qmd_path = os.path.join(tut_dir, f"{slug}.qmd")
nb_path = os.path.join(
    "/home/rstudio/.gemini/antigravity-cli/brain/3c083e91-c120-498d-a0be-f6829142da18/scratch/PythonDataScienceHandbook/notebooks",
    nb_name,
)

errors = []

if not os.path.isfile(qmd_path):
    print(f"FAIL: {qmd_path} does not exist.")
    sys.exit(1)

# 1. Check portable paths (<= 100 bytes)
for root, _, files in os.walk(tut_dir):
    for f in files:
        rel = os.path.relpath(os.path.join(root, f), pkg_root)
        full_pkg_path = f"vanderplas.handbook/{rel}"
        if len(full_pkg_path.encode("utf-8")) > 100:
            errors.append(f"Path exceeds 100 bytes: {full_pkg_path}")

text = open(qmd_path, encoding="utf-8").read()
lines = text.splitlines()

# 2. Check required strings and forbidden strings
if re.search(r"(?<![A-Za-z0-9_-])(analysis\.qmd|analysis_files|analysis\.html)\b", text):
    errors.append("Mentions analysis.qmd/analysis_files/analysis.html instead of work.qmd/work_files/work.html")
_no_fence = re.sub(r"^(`{3,}).*?^\1[ \t]*$", "", text, flags=re.S | re.M)
_bad_inline_r = re.findall(r"`r\s+[^`]+`", _no_fence)
if _bad_inline_r:
    errors.append(f"Contains inline `r ...` backticks that knitr parses as R code: {_bad_inline_r}")
if "work.qmd" not in text:
    errors.append("Missing work.qmd")
if "Chrome or Edge" not in text:
    errors.append("Missing 'Chrome or Edge' browser note in Introduction")
if "CC BY-NC-ND 3.0 US license" not in text:
    errors.append("Missing 'CC BY-NC-ND 3.0 US license' acknowledgment in Summary")
if "https://jakevdp.github.io/PythonDataScienceHandbook/" not in text:
    errors.append("Missing link to https://jakevdp.github.io/PythonDataScienceHandbook/")
if f'filename_prefix = "{slug}"' not in text:
    errors.append(f'Missing filename_prefix = "{slug}"')

# 3. Count exercises and voice questions
ex_headings = re.findall(r"^### Exercise (\d+)\s*$", text, flags=re.M)
n_ex = len(ex_headings)
if not (25 <= n_ex <= 35):
    errors.append(f"Exercise count is {n_ex}, expected 25..35")

voice_count = len(re.findall(r"allow_audio\s*=\s*TRUE", text))
if not (2 <= voice_count <= 6):
    errors.append(f"Voice question count is {voice_count}, expected 3..4 (allowed 2..6)")

# 4. Check section exercise numbering and chunk labels
sections = re.split(r"^##\s+(.+?)\s*$", text, flags=re.M)
# sections[0] = preamble, then pairs (sec_title, sec_body)
for idx in range(1, len(sections), 2):
    sec_title = sections[idx].strip()
    sec_body = sections[idx + 1]
    sec_slug = re.sub(r"[^a-z0-9]+", "-", sec_title.lower()).strip("-")
    ex_nums = [int(x) for x in re.findall(r"^### Exercise (\d+)\s*$", sec_body, flags=re.M)]
    if ex_nums and ex_nums != list(range(1, len(ex_nums) + 1)):
        errors.append(f"Section '{sec_title}' has non-sequential Exercise numbers: {ex_nums}")
    # Check python chunks have #| label:
    for m in re.finditer(r"^```\{python([^\}]*)\}\n(.*?)^```\s*$", sec_body, flags=re.M | re.S):
        hdr, body = m.group(1).strip(), m.group(2)
        if hdr:
            errors.append(f"Section '{sec_title}' has inline options in ```{{python {hdr}}}")
        if not re.search(r"^#\|\s*label\s*:", body, flags=re.M):
            errors.append(f"Section '{sec_title}' has a {{python}} chunk without #| label:")
        if ("plt.show()" in body or "sns." in body and "plot" in body) and "plt.show()" in body:
            if not re.search(r"^#\|\s*fig-alt\s*:", body, flags=re.M):
                errors.append(f"Section '{sec_title}' has a plotting {{python}} chunk without #| fig-alt:")

# 5. Run verbatim.py
verb = subprocess.run(
    ["/opt/venv/bin/python3", os.path.join(pkg_root, "tools", "verbatim.py"), qmd_path, nb_path],
    capture_output=True,
    text=True,
)
if verb.returncode != 0:
    near_lines = [l for l in verb.stdout.splitlines() if l.startswith("NEAR!")]
    errors.append("verbatim.py found NEAR-MISS adapted sentences:\n  " + "\n  ".join(near_lines))

# 6. Run learnr2::check_tutorial
r_chk = subprocess.run(
    [
        "Rscript",
        "-e",
        f'p <- learnr2::check_tutorial("{tut_dir}", error = FALSE); if (nrow(p) > 0) {{ print(p); quit(status = 1) }}',
    ],
    capture_output=True,
    text=True,
)
if r_chk.returncode != 0:
    errors.append("learnr2::check_tutorial failed:\n" + r_chk.stdout + r_chk.stderr)

# 7. Execute all {python} chunks in an isolated working copy (copying any shared data files declared in setup)
py_chunks = re.findall(r"^```\{python\}\n(.*?)^```\s*$", text, flags=re.M | re.S)
shared_matches = re.findall(
    r'system\.file\(\s*"tutorials",\s*"([^"]+)",\s*"data",\s*"([^"]+)"', text
)

with tempfile.TemporaryDirectory() as tmpd:
    # Copy local data/ if exists
    local_data = os.path.join(tut_dir, "data")
    if os.path.isdir(local_data):
        os.makedirs(os.path.join(tmpd, "data"), exist_ok=True)
        for fn in os.listdir(local_data):
            src_f = os.path.join(local_data, fn)
            if os.path.isfile(src_f):
                import shutil
                shutil.copy2(src_f, os.path.join(tmpd, "data", fn))
    # Copy shared data files
    for home_slug, data_fn in shared_matches:
        home_f = os.path.join(pkg_root, "inst", "tutorials", home_slug, "data", data_fn)
        if not os.path.isfile(home_f):
            errors.append(f"Shared data file missing: {home_f}")
        else:
            os.makedirs(os.path.join(tmpd, "data"), exist_ok=True)
            import shutil
            shutil.copy2(home_f, os.path.join(tmpd, "data", data_fn))

    # Build combined python script
    script_parts = [
        "import matplotlib\nmatplotlib.use('Agg')\nimport matplotlib.pyplot as plt\n"
    ]
    for idx, ch in enumerate(py_chunks):
        has_err_opt = bool(re.search(r"^#\|\s*error\s*:\s*true", ch, flags=re.M))
        code_lines = [l for l in ch.splitlines() if not l.startswith("#|")]
        code_str = "\n".join(code_lines)
        if has_err_opt:
            indented = "\n".join("    " + l for l in code_lines)
            script_parts.append(f"try:\n{indented}\nexcept Exception:\n    pass\nplt.close('all')\n")
        else:
            script_parts.append(f"# --- chunk {idx} ---\n{code_str}\nplt.close('all')\n")

    runner_path = os.path.join(tmpd, "_run_chunks.py")
    with open(runner_path, "w", encoding="utf-8") as f:
        f.write("\n".join(script_parts))

    t0 = time.time()
    py_run = subprocess.run(
        ["/opt/venv/bin/python3", runner_path],
        cwd=tmpd,
        capture_output=True,
        text=True,
        timeout=30,
    )
    dt = time.time() - t0
    if py_run.returncode != 0:
        errors.append(f"Python chunk execution failed:\n{py_run.stderr}")
    elif dt > 25.0:
        errors.append(f"Python chunks took {dt:.1f}s (> 25s limit); optimize for fast rendering!")

if errors:
    print(f"FAIL [{slug}]:")
    for e in errors:
        print(" -", e)
    sys.exit(1)

print(f"PASS [{slug}]: {n_ex} exercises, {voice_count} voice questions, {dt:.2f}s Python runtime.")
