/* 시험 모드 파이썬 실행 워커.
   메인 화면과 분리해 두어서, 실제 시험처럼 "실행 1분 제한"을 걸고 시간이 넘으면 워커를 통째로 종료(강제 취소)할 수 있다. */
importScripts("https://cdn.jsdelivr.net/pyodide/v0.26.4/full/pyodide.js");

let py = null;

const HELPER = `
import sys, io, os, json, shutil, contextlib, traceback, warnings
warnings.simplefilter("default")
_job = [0]
_GRADER = {}

def load_grader(src):
    ns = {"__name__": "exam_grader"}
    exec(src, ns)
    _GRADER.update(ns)

def run_job(code, files_json, grade_json):
    files = json.loads(files_json)
    _job[0] += 1
    work = "/home/pyodide/job%d" % _job[0]
    shutil.rmtree(work, ignore_errors=True)
    os.makedirs(work + "/data")
    os.chdir(work)
    for name, text in files.items():
        with open("data/" + name, "w", encoding="utf-8", newline="") as f:
            f.write(text)
    buf = io.StringIO()
    err = ""
    ns = {"__name__": "__main__"}
    with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
        try:
            exec(compile(code, "<코드>", "exec"), ns)
        except SyntaxError as e:
            err = "SyntaxError: " + str(e.msg) + " (줄 " + str(e.lineno) + ")"
        except BaseException as e:
            line = ""
            for fr in traceback.extract_tb(e.__traceback__):
                if fr.filename == "<코드>":
                    line = " (줄 " + str(fr.lineno) + ")"
            err = type(e).__name__ + ": " + str(e) + line
    made = {}
    for n in sorted(os.listdir(work)):
        if n != "data" and os.path.isfile(n):
            try:
                with open(n, "r", encoding="utf-8") as f:
                    made[n] = f.read()
            except Exception:
                made[n] = ""
    grade = None
    if grade_json:
        g = json.loads(grade_json)
        fn = g["filename"]
        text = made.get(fn)
        others = {k: v for k, v in made.items() if k != fn and k.lower().endswith(".csv")}
        if err and text is None:
            grade = {"score": 0, "metric": None, "tier": 0, "deduct": 0, "notes": ["코드 실행 중 오류가 나서 result.csv가 만들어지지 않았습니다. 0점"], "max": g["tiers"][0][1]}
        else:
            grade = _GRADER["grade_t2"](text, others, g["answer"], g["spec"], g["tiers"], g["nrows"])
            grade = json.loads(json.dumps(grade, default=lambda o: o.item() if hasattr(o, "item") else str(o)))
    os.chdir("/home/pyodide")
    return json.dumps({"out": buf.getvalue(), "err": err, "files": {k: len(v) for k, v in made.items()}, "grade": grade}, ensure_ascii=False)
`;

async function init(msg) {
  try {
    postMessage({ type: "status", text: "파이썬 엔진을 불러오는 중… (처음 한 번만, 몇 초 걸려요)" });
    py = await loadPyodide();
    postMessage({ type: "status", text: "라이브러리를 불러오는 중… (numpy, pandas, scipy, scikit-learn) 처음엔 1분 정도 걸릴 수 있어요" });
    await py.loadPackage(msg.packages || []);
    py.runPython(HELPER);
    py.globals.get("load_grader")(msg.grader);
    postMessage({ type: "ready" });
  } catch (e) {
    postMessage({ type: "fatal", text: String((e && e.message) || e) });
  }
}

self.onmessage = (ev) => {
  const m = ev.data;
  if (m.cmd === "init") { init(m); return; }
  if (m.cmd === "run") {
    try {
      const raw = py.globals.get("run_job")(m.code, JSON.stringify(m.files), m.grade ? JSON.stringify(m.grade) : "");
      postMessage({ type: "result", id: m.id, ...JSON.parse(raw) });
    } catch (e) {
      postMessage({ type: "result", id: m.id, out: "", err: "엔진 오류: " + String((e && e.message) || e), files: {}, grade: null });
    }
  }
};
