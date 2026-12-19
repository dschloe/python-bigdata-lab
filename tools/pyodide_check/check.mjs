// 브라우저(daylang py-lab-worker.js)와 같은 Pyodide 0.27.2로 docs/content.json 의 수업을 돌린다.
//   정답: 앞 문제 정답을 조용히 실행 → 이 문제 정답 → 채점. ✅만 나와야 한다.
//   오답: 문제의 "wrong"(그럴듯한 오답 코드)을 같은 방식으로 실행 → 채점에 ❌가 나와야 한다.
// 사용법: cd tools/pyodide_check && npm install && node check.mjs <트랙 id 또는 수업 id 일부> ...
import { readFileSync } from "node:fs";
import { loadPyodide } from "pyodide";

const content = JSON.parse(readFileSync(process.env.LAB_CONTENT_OUT || new URL("../../docs/content.json", import.meta.url), "utf8"));
const want = process.argv.slice(2);
const lessons = content.tracks
  .flatMap((t) => t.lessons.map((l) => ({ ...l, track: t.id })))
  .filter((l) => !want.length || want.some((w) => l.track === w || l.id.includes(w)));

const LAB_PY = `
import sys, io, contextlib, traceback, json
def _fail(e, fname):
    if isinstance(e, SyntaxError):
        return "SyntaxError: " + str(e.msg) + " (줄 " + str(e.lineno) + ")"
    line = ""
    for fr in traceback.extract_tb(e.__traceback__):
        if fr.filename == fname:
            line = " (줄 " + str(fr.lineno) + ")"
    return type(e).__name__ + ": " + str(e) + line

def _lab(payload):
    p = json.loads(payload)
    ns = {"__name__": "__main__"}
    if any("matplotlib" in s or ".plot(" in s or "seaborn" in s for s in [p["code"], *p["setups"]]):
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot
    def quiet(src):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
            try:
                exec(compile(src, "<setup>", "exec"), ns)
            except BaseException:
                pass
    quiet(p["helper"])
    for s in p["setups"]:
        quiet(s)
    plt = sys.modules.get("matplotlib.pyplot")
    if plt is not None:
        plt.close("all")
    err = ""
    out = io.StringIO()
    try:
        with contextlib.redirect_stdout(out):
            exec(compile(p["code"], "<코드>", "exec"), ns)
    except BaseException as e:
        err = _fail(e, "<코드>")
    check_out, check_err = "", ""
    if not err:
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            try:
                exec(compile(p["check"], "<채점>", "exec"), ns)
            except BaseException as e:
                check_err = _fail(e, "<채점>")
        check_out = buf.getvalue()
    plt = sys.modules.get("matplotlib.pyplot")
    nfig = len(plt.get_fignums()) if plt is not None else 0
    if plt is not None:
        plt.close("all")
    return json.dumps({"err": err, "checkOut": check_out, "checkErr": check_err, "nfig": nfig})
`;

const py = await loadPyodide();
py.setStderr({ batched: () => {} });
py.runPython("import warnings; warnings.simplefilter('ignore')");
py.FS.mkdirTree("/home/pyodide/data");
let bad = 0, total = 0, wrongs = 0;
const noWrong = [];
for (const l of lessons) {
  const pk = l.packages || [];
  const pypi = pk.filter((p) => p === "seaborn");
  await py.loadPackage([...pk.filter((p) => p !== "seaborn"), ...(pypi.length ? ["micropip"] : [])]);
  if (pypi.length) await py.pyimport("micropip").install(pypi);
  const src = [content.helper, ...l.problems.flatMap((p) => [p.solution, p.check])].join("\n");
  if (/\.plot\(/.test(src)) await py.loadPackage(["matplotlib"]);
  await py.loadPackagesFromImports(src);
  py.runPython("import os, shutil; os.chdir('/home/pyodide'); shutil.rmtree('data', ignore_errors=True); os.makedirs('data')");
  for (const [name, text] of Object.entries(l.data || {})) py.FS.writeFile(`/home/pyodide/data/${name}`, text);
  const scope = py.toPy({});
  py.runPython(LAB_PY, { globals: scope });
  const fn = scope.get("_lab");
  const run = (code, i) =>
    JSON.parse(fn(JSON.stringify({ helper: content.helper, setups: l.problems.slice(0, i).map((q) => q.solution), code, check: l.problems[i].check })));
  const lines = [];
  l.problems.forEach((p, i) => {
    total++;
    const r = run(p.solution, i);
    const ok = !r.err && !r.checkErr && r.checkOut.includes("✅") && !r.checkOut.includes("❌");
    let wrongNote = "오답 없음";
    if (p.wrong) {
      wrongs++;
      const w = run(p.wrong, i);
      const caught = w.checkOut.includes("❌");
      wrongNote = caught ? "오답 ❌" : w.err || w.checkErr ? `오답 오류(${(w.err || w.checkErr).slice(0, 60)})` : "오답이 통과함!";
      if (!caught) bad++;
    } else noWrong.push(`${l.id}#${i + 1}`);
    if (!ok) bad++;
    lines.push(`  ${ok ? "✅" : "❌"} ${i + 1}. ${p.title} · ${wrongNote}${r.nfig ? ` · 그림 ${r.nfig}` : ""}`);
    if (!ok) lines.push("     " + (r.err || r.checkErr || r.checkOut).trim().split("\n").join("\n     "));
  });
  fn.destroy();
  scope.destroy();
  console.log(`${l.id} (${l.problems.length}문제, ${pk.join(" ")})\n${lines.join("\n")}`);
}
console.log(`\n${lessons.length}수업 ${total}문제, 오답 ${wrongs}개 시험, 문제 ${bad}건${noWrong.length ? `, 오답 없는 문제: ${noWrong.join(" ")}` : ""}`);
process.exit(bad ? 1 : 0);
