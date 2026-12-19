// Run every AI-track problem in Pyodide 0.27.2 (the site's engine), the way py-lab-worker.js does:
// helper -> earlier solutions (quiet) -> code -> check. Solutions must be all ✅; stubs and wrong answers must not.
import { loadPyodide } from "pyodide";
import fs from "node:fs";

const dumpPath = process.argv[2];
const only = process.argv[3] || "";
const dump = JSON.parse(fs.readFileSync(dumpPath, "utf8"));
let py, run;

const RUN = `
import io, contextlib, json, sys
def _run(helper, setups, code, check):
    ns = {"__name__": "__main__"}
    def quiet(src):
        b = io.StringIO()
        with contextlib.redirect_stdout(b), contextlib.redirect_stderr(b):
            try: exec(compile(src, "<setup>", "exec"), ns)
            except BaseException: pass
    quiet(helper)
    for s in setups: quiet(s)
    err = ""
    b = io.StringIO()
    try:
        with contextlib.redirect_stdout(b), contextlib.redirect_stderr(b):
            exec(compile(code, "<code>", "exec"), ns)
    except BaseException as e:
        err = type(e).__name__ + ": " + str(e)
    out = ""
    if not err:
        b = io.StringIO()
        with contextlib.redirect_stdout(b):
            try: exec(compile(check, "<check>", "exec"), ns)
            except BaseException as e: out = "CHECKERR " + type(e).__name__ + ": " + str(e)
        out = b.getvalue() + out
    plt = sys.modules.get("matplotlib.pyplot")
    if plt is not None: plt.close("all")
    return json.dumps({"err": err, "out": out})
`;
let bad = 0, nsol = 0, nwrong = 0;
for (const le of dump.lessons) {
  if (only && !le.slug.startsWith(only)) continue;
  // A fresh engine per lesson, like a learner opening that lesson first: packages come only from its imports.
  py = await loadPyodide({ stdout: () => {}, stderr: () => {} });
  py.runPython("import warnings; warnings.simplefilter('ignore')");
  py.runPython(RUN);
  run = py.globals.get("_run");
  const src = le.problems.map((p) => p.solution + p.check).join("\n");
  if (/matplotlib|\.plot\(/.test(src)) {
    await py.loadPackage(["matplotlib"]);
    py.runPython("import matplotlib; matplotlib.use('Agg')");
  }
  py.FS.mkdirTree("/home/pyodide/data");
  for (const [name, text] of Object.entries(le.data)) py.FS.writeFile(`/home/pyodide/data/${name}`, text);
  py.runPython("import os; os.chdir('/home/pyodide')");
  for (const [i, p] of le.problems.entries()) {
    const setups = le.problems.slice(0, i).map((q) => q.solution);
    // Like the worker: load only what this run's sources import.
    const go = async (code) => {
      await py.loadPackagesFromImports([dump.helper, ...setups, code, p.check].join("\n"));
      return JSON.parse(run(dump.helper, py.toPy(setups), code, p.check));
    };
    const t0 = Date.now();
    const s = await go(p.solution);
    const ms = Date.now() - t0;
    nsol++;
    const ok = !s.err && s.out.includes("✅") && !s.out.includes("❌") && !s.out.includes("CHECKERR");
    if (!ok) { bad++; console.log(`❌ ${le.slug} #${i + 1} solution:`, s.err || s.out); }
    if (ms > 4000) console.log(`⏱ ${le.slug} #${i + 1}: ${ms} ms`);
    const st = await go(p.stub);
    if (!st.err && !st.out.includes("❌")) { bad++; console.log(`❌ ${le.slug} #${i + 1} stub passes`); }
    for (const w of p.wrong) {
      nwrong++;
      const r = await go(w);
      if (!r.err && !r.out.includes("❌") && !r.out.includes("CHECKERR")) { bad++; console.log(`❌ ${le.slug} #${i + 1} wrong passes:\n${w.slice(0, 300)}`); }
    }
  }
  console.log(`${le.slug}: done`);
}
console.log(`Pyodide: ${nsol} solutions, ${nwrong} wrong answers, problems found: ${bad}`);
process.exit(bad ? 1 : 0);
