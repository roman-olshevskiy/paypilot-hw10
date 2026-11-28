"""Run the real control baseline and publish HTML/Markdown plus timestamped raw evidence."""
import ast
import datetime as dt
import hashlib
import html
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import time
import uuid
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]


def main():
    started = dt.datetime.now(dt.timezone.utc)
    stamp = started.strftime("%Y%m%dT%H%M%S%fZ")
    folder = ROOT / "reports" / ("control-baseline-" + stamp + "-" + uuid.uuid4().hex[:6])
    folder.mkdir()
    source = ROOT / "tests/manual/test_fx_manual.py"
    source_bytes = source.read_bytes()
    source_hash = hashlib.sha256(source_bytes).hexdigest()
    xml_path = folder / "pytest.xml"
    command = [sys.executable, "-m", "pytest", "tests/manual", "-v", "-p", "no:cacheprovider", "--junitxml=" + str(xml_path)]
    env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
    timer = time.perf_counter()
    proc = subprocess.run(command, cwd=ROOT, env=env, capture_output=True, text=True, encoding="utf-8")
    elapsed = time.perf_counter() - timer
    ended = dt.datetime.now(dt.timezone.utc)
    log = proc.stdout + proc.stderr
    (folder / "pytest.log").write_bytes(log.encode("utf-8"))
    if not xml_path.exists():
        print(log)
        raise RuntimeError("pytest produced no JUnit XML; see timestamped pytest.log")
    cases = []
    for node in ET.parse(xml_path).getroot().iter("testcase"):
        status = "FAILED" if node.find("failure") is not None else "ERROR" if node.find("error") is not None else "SKIPPED" if node.find("skipped") is not None else "PASSED"
        cases.append({"name": node.attrib["name"], "status": status, "seconds": float(node.attrib.get("time", 0))})
    counts = {status: sum(c["status"] == status for c in cases) for status in ["PASSED", "FAILED", "ERROR", "SKIPPED"]}
    functions = sum(isinstance(n, ast.FunctionDef) and n.name.startswith("test_") for n in ast.parse(source_bytes.decode("utf-8")).body)
    if source.read_bytes() != source_bytes:
        raise RuntimeError("Test file changed during execution; no latest report published")
    manifest = {"started_utc": started.isoformat(), "finished_utc": ended.isoformat(), "interpreter": sys.executable, "python": sys.version.split()[0], "command": command, "exit_code": proc.returncode, "wall_seconds": round(elapsed, 6), "test_functions": functions, "test_cases": len(cases), "counts": counts, "test_file_sha256": source_hash, "new_model_calls": 0, "scope": "Real pytest execution of the control baseline on original module. Test runtime is not human writing or review time."}
    (folder / "run.json").write_bytes((json.dumps(manifest, ensure_ascii=False, indent=2) + "\n").encode("utf-8"))
    relative = folder.relative_to(ROOT / "reports").as_posix()
    summary = f"{len(cases)} cases: {counts['PASSED']} passed, {counts['FAILED']} failed, {counts['ERROR']} errors, {counts['SKIPPED']} skipped"
    md = f"# Control baseline · pytest report\n\n**{summary}** · {functions} test functions.\n\nStarted (UTC): {started.isoformat()}  \nFinished (UTC): {ended.isoformat()}  \nInterpreter: `{sys.executable}`  \nPython: {sys.version.split()[0]} · pytest exit: {proc.returncode} · process wall time: {elapsed:.3f} s.\n\nThis is real pytest output on the original module; runtime is not human authoring/review time. No Claude Code/API generation was performed.\n\n[HTML report](control-baseline-report.html) · [JUnit XML]({relative}/pytest.xml) · [Full console log]({relative}/pytest.log) · [Run manifest]({relative}/run.json) · [Test scenarios](../tests/manual/test_fx_manual.py).\n\n| Test case | Result | Time, s |\n|---|---|---|\n"
    md += "\n".join(f"| `{c['name']}` | {c['status']} | {c['seconds']:.6f} |" for c in cases)
    md += f"\n\nTest-file SHA256: `{source_hash}`.\n"
    (ROOT / "reports/control-baseline-report.md").write_bytes(md.encode("utf-8"))
    rows = "".join(f"<tr><td><code>{html.escape(c['name'])}</code></td><td class='{c['status']}'>{c['status']}</td><td>{c['seconds']:.6f}</td></tr>" for c in cases)
    page = "<!doctype html><html lang='uk'><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>Control baseline · pytest</title><style>body{font:16px/1.5 system-ui,sans-serif;color:#17263a;background:#f5f7fa;margin:0}main{max-width:1200px;margin:auto;padding:32px}table{border-collapse:collapse;background:white;width:100%}td,th{padding:10px;text-align:left;border-bottom:1px solid #dce3ea}code{overflow-wrap:anywhere}a{color:#175da2}.PASSED{color:#176834}.FAILED,.ERROR{color:#a12020}pre{white-space:pre-wrap;overflow-wrap:anywhere;padding:16px;background:white}.summary{font-size:20px;font-weight:700}</style><main><h1>Control baseline · pytest</h1>"
    page += f"<p class='summary'>{html.escape(summary)}</p><p>{functions} test functions; parameterization expands them into {len(cases)} cases.</p><p>Started (UTC): {started.isoformat()}<br>Finished (UTC): {ended.isoformat()}<br>Interpreter: <code>{html.escape(sys.executable)}</code><br>Python: {sys.version.split()[0]} · exit: {proc.returncode} · process wall time: {elapsed:.3f} s.</p>"
    page += "<p>Фактичний запуск pytest на оригінальному модулі. Час процесу не є часом написання або рев’ю людиною. Модельних викликів немає.</p>"
    page += f"<nav><a href='{relative}/pytest.xml'>JUnit XML</a> · <a href='{relative}/pytest.log'>Повний лог</a> · <a href='{relative}/run.json'>Маніфест запуску</a> · <a href='../tests/manual/test_fx_manual.py'>Тести зі сценаріями</a></nav><table><thead><tr><th>Test case</th><th>Result</th><th>Time, s</th></tr></thead><tbody>{rows}</tbody></table><details><summary>Повний консольний вивід</summary><pre>{html.escape(log)}</pre></details><p>Test-file SHA256: <code>{source_hash}</code></p></main></html>"
    (ROOT / "reports/control-baseline-report.html").write_bytes(page.encode("utf-8"))
    shutil.copyfile(xml_path, ROOT / "reports/control-baseline-pytest.xml")
    print(summary)
    print("HTML: " + str(ROOT / "reports/control-baseline-report.html"))
    return proc.returncode


if __name__ == "__main__":
    sys.exit(main())
