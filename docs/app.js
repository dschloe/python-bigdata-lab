(() => {
"use strict";

const app = document.getElementById("app");
let CONTENT = null;
let pyodide = null, pyReady = null;
const loadedPkgs = new Set();
const lessonReady = {};          // lessonId -> Promise
const applied = {};              // lessonId -> Set(problem idx) : 이미 네임스페이스에 반영된 문제
const drafts = {};               // "lessonId#idx" -> 작성 중인 코드
const fails = {};                // "lessonId#idx" -> 제출 실패 횟수
const hintShown = {};            // "lessonId#idx" -> 보여준 힌트 단계
let editor = null;

/* ---------- 진행도 저장 (localStorage 실패해도 동작) ---------- */
const store = {
  get() { try { return JSON.parse(localStorage.getItem("pbl:v1") || "{}"); } catch (e) { return {}; } },
  set(o) { try { localStorage.setItem("pbl:v1", JSON.stringify(o)); } catch (e) { /* 무시 */ } },
};
const isDone = (lid, i) => !!((store.get()[lid] || {})[i]);
function markDone(lid, i) { const s = store.get(); (s[lid] = s[lid] || {})[i] = 1; store.set(s); }
const doneCount = (le) => le.problems.filter((_, i) => isDone(le.id, i)).length;

/* ---------- 유틸 ---------- */
const md = (t) => (window.marked ? marked.parse(t || "") : (t || ""));
function el(html) { const d = document.createElement("div"); d.innerHTML = html.trim(); return d.firstElementChild; }
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const findTrack = (id) => CONTENT.tracks.find((t) => t.id === id);
const findLesson = (id) => { for (const t of CONTENT.tracks) for (const l of t.lessons) if (l.id === id) return [t, l]; return [null, null]; };

/* ---------- Pyodide ---------- */
const PY_HELPERS = `
import sys, io, contextlib, traceback, os, warnings, base64
warnings.filterwarnings("ignore")
_NS = {}
def reset(lid, helper):
    ns = {"__name__": "__main__"}
    exec(helper, ns)
    _NS[lid] = ns
def run(lid, src):
    ns = _NS[lid]
    if ("matplotlib" in src or ".plot(" in src) and "matplotlib.pyplot" not in sys.modules:
        try:
            import matplotlib
            matplotlib.use("Agg")  # 그림은 figs()가 PNG로 꺼내 콘솔에 붙인다
        except BaseException:
            pass
    buf = io.StringIO()
    err = ""
    with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
        try:
            exec(compile(src, "<코드>", "exec"), ns)
        except SyntaxError as e:
            err = "SyntaxError: " + str(e.msg) + " (줄 " + str(e.lineno) + ")"
        except BaseException as e:
            line = ""
            for fr in traceback.extract_tb(e.__traceback__):
                if fr.filename == "<코드>":
                    line = " (줄 " + str(fr.lineno) + ")"
            err = type(e).__name__ + ": " + str(e) + line
    return [buf.getvalue(), err]
def figs():
    plt = sys.modules.get("matplotlib.pyplot")
    if plt is None:
        return []
    out = []
    for n in plt.get_fignums()[:4]:
        buf = io.BytesIO()
        plt.figure(n).savefig(buf, format="png", dpi=90, bbox_inches="tight")
        out.append("data:image/png;base64," + base64.b64encode(buf.getvalue()).decode())
    plt.close("all")
    return out
def write_data(files):
    os.makedirs("data", exist_ok=True)
    for k, v in files.items():
        with open("data/" + k, "w", encoding="utf-8") as f:
            f.write(v)
`;

function ensurePyodide(status) {
  if (!pyReady) {
    pyReady = (async () => {
      status("파이썬 엔진을 불러오는 중… (처음 한 번만, 몇 초 걸려요)");
      pyodide = await loadPyodide();
      pyodide.runPython(PY_HELPERS);
      return pyodide;
    })().catch((e) => { pyReady = null; throw e; });
  }
  return pyReady;
}

function ensureLesson(lesson, status) {
  if (!lessonReady[lesson.id]) {
    lessonReady[lesson.id] = (async () => {
      await ensurePyodide(status);
      const need = lesson.packages.filter((p) => !loadedPkgs.has(p));
      if (need.length) {
        status("라이브러리를 불러오는 중… (" + need.join(", ") + ") 처음 한 번만 1분 정도 걸릴 수 있어요");
        // seaborn은 Pyodide 기본 패키지가 아니라 PyPI에서 micropip으로 받는다 (순수 파이썬, 그 수업에서만).
        const PYPI = ["seaborn"];
        const builtin = need.filter((p) => !PYPI.includes(p));
        const pypi = need.filter((p) => PYPI.includes(p));
        await pyodide.loadPackage(pypi.length ? [...builtin, "micropip"] : builtin);
        if (pypi.length) await pyodide.pyimport("micropip").install(pypi);
        need.forEach((p) => loadedPkgs.add(p));
      }
      pyodide.globals.get("reset")(lesson.id, CONTENT.helper);
      if (Object.keys(lesson.data).length) pyodide.globals.get("write_data")(pyodide.toPy(lesson.data));
      applied[lesson.id] = new Set();
      return true;
    })().catch((e) => { delete lessonReady[lesson.id]; throw e; });
  }
  return lessonReady[lesson.id];
}

const pyRun = (lid, src) => pyodide.globals.get("run")(lid, src).toJs();
/* 코드가 남긴 matplotlib 그림을 콘솔 아래에 붙인다 (없으면 아무것도 안 함) */
function showFigs(con) {
  for (const url of pyodide.globals.get("figs")().toJs()) {
    const im = document.createElement("img");
    im.src = url; im.alt = "그래프"; im.className = "fig";
    con.appendChild(im);
  }
}

/* 앞 문제를 건너뛰고 왔다면 정답 코드로 조용히 이어 붙여 변수·데이터를 준비한다 */
function applyEarlier(lesson, idx) {
  for (let j = 0; j < idx; j++) {
    if (applied[lesson.id].has(j)) continue;
    pyRun(lesson.id, lesson.problems[j].solution);
    applied[lesson.id].add(j);
  }
}

/* ---------- 화면 ---------- */
function progressBar(done, total) {
  const pct = total ? Math.round((done / total) * 100) : 0;
  return `<div class="bar"><i style="width:${pct}%"></i></div>`;
}

function renderHome() {
  document.title = "Python·빅분기 Lab";
  const cards = CONTENT.tracks.map((t) => {
    const total = t.lessons.reduce((a, l) => a + l.problems.length, 0);
    const done = t.lessons.reduce((a, l) => a + doneCount(l), 0);
    return `<a class="card" href="#/t/${t.id}"><h3>${esc(t.title)}</h3><p>${esc(t.desc)}</p>
      <div class="meta">${t.lessons.length}개 코스 · 문제 ${total}개 · 완료 ${done}</div>${progressBar(done, total)}</a>`;
  }).join("");
  app.innerHTML = `
    <h1>설치 없이, 브라우저에서 바로 코딩</h1>
    <p class="lead">개념을 읽고 → 빈칸을 채워 실행하고 → 제출하면 바로 채점됩니다. 틀리면 힌트가 나와요.</p>
    <div class="grid">${cards}</div>
    <div class="banner">📅 <b>daylang</b>에서는 선형대수·통계·머신러닝 이론을 하루 한 문제씩 풀 수 있어요.
      이론은 <a href="https://daylang.com/data" target="_blank" rel="noopener">daylang 데이터분석</a>에서, 코딩 실습은 여기서 이어가세요.<br>
      🎯 <b><a href="exam.html">시험 모드</a></b>에서 실제 시험환경(180분 타이머, 답안 제출 화면, 메모장, result.csv 채점)을 그대로 연습해 보세요.<br>
      값을 답안 칸에 입력하는 방식은 <a href="https://daylang.com/bigdata/practice" target="_blank" rel="noopener">daylang 빅분기 실기 연습</a>에도 있어요.</div>`;
}

function renderTrack(tid) {
  const t = findTrack(tid);
  if (!t) return renderHome();
  document.title = t.title + " · Python·빅분기 Lab";
  const cards = t.lessons.map((l) => {
    const done = doneCount(l);
    const first = l.problems.findIndex((_, i) => !isDone(l.id, i));
    const go = first === -1 ? 0 : first;
    return `<a class="card" href="#/l/${l.id}/${go}"><h3>${esc(l.title)}</h3>
      <p>${esc((l.intro || "").split("  \n")[0].replace(/\*\*/g, ""))}</p>
      <div class="meta">문제 ${l.problems.length}개 · 완료 ${done}</div>${progressBar(done, l.problems.length)}</a>`;
  }).join("");
  app.innerHTML = `<div class="crumbs"><a href="#/">홈</a> › ${esc(t.title)}</div>
    <h1>${esc(t.title)}</h1><p class="lead">${esc(t.desc)}</p><div class="grid">${cards}</div>`;
}

function printLines(con, text) {
  for (const line of text.split("\n")) {
    if (!line && text.endsWith("\n")) continue;
    const s = document.createElement("div");
    s.textContent = line;
    if (line.startsWith("✅")) s.className = "ok";
    else if (line.startsWith("❌")) s.className = "bad";
    else if (line.trim().startsWith("💡")) s.className = "hint";
    con.appendChild(s);
  }
}

function renderLesson(lid, idx) {
  const [track, lesson] = findLesson(lid);
  if (!lesson) return renderHome();
  idx = Math.max(0, Math.min(lesson.problems.length - 1, idx | 0));
  const p = lesson.problems[idx];
  const key = lid + "#" + idx;
  document.title = lesson.title + " · Python·빅분기 Lab";

  const steps = lesson.problems.map((_, i) =>
    `<a href="#/l/${lid}/${i}" class="${i === idx ? "cur" : ""} ${isDone(lid, i) ? "done" : ""}">${i + 1}</a>`).join("");
  const prev = idx > 0 ? `<a href="#/l/${lid}/${idx - 1}">← 이전 문제</a>` : `<span></span>`;
  const next = idx < lesson.problems.length - 1
    ? `<a href="#/l/${lid}/${idx + 1}">다음 문제 →</a>` : `<a href="#/t/${track.id}">코스 목록으로 →</a>`;

  app.innerHTML = `
    <div class="crumbs"><a href="#/">홈</a> › <a href="#/t/${track.id}">${esc(track.title)}</a> › ${esc(lesson.title)}</div>
    <h1>${esc(lesson.title)}</h1>
    <div class="steps">${steps}</div>
    <div class="lesson">
      <section class="pane">
        <div class="pane-h">📘 Exercise <span class="badge">${esc(p.level)}</span><span class="spacer"></span><span class="status">${idx + 1} / ${lesson.problems.length}</span></div>
        <div class="pane-b" id="left">
          ${md(p.concept)}
          <h3>문제 ${idx + 1}. ${esc(p.title)}</h3>
          <div class="instr"><b>Instructions</b>${md(p.prompt)}</div>
          <div id="hintArea"></div><div id="resultArea"></div><div id="solArea"></div>
        </div>
      </section>
      <section class="pane">
        <div class="pane-h">script.py <span class="spacer"></span><span class="status" id="status"></span></div>
        <div id="ed"></div>
        <div class="toolbar">
          <button class="run" id="bRun">▶ 실행</button>
          <button class="primary" id="bSubmit">제출하고 채점</button>
          <button id="bHint">💡 힌트</button>
          <button id="bSol" disabled title="두 번 틀리면 열려요">정답 보기</button>
          <span class="spacer"></span>
          <button id="bReset">처음으로</button>
        </div>
        <div class="console" id="con"><span class="dim">▶ 실행 결과와 채점 결과가 여기에 나옵니다. (Ctrl+Enter: 실행)</span></div>
      </section>
    </div>
    <div class="nav2">${prev}${next}</div>`;

  const status = (t) => { document.getElementById("status").textContent = t || ""; };
  const con = document.getElementById("con");
  const resultArea = document.getElementById("resultArea");
  const bRun = document.getElementById("bRun"), bSubmit = document.getElementById("bSubmit");
  const bHint = document.getElementById("bHint"), bSol = document.getElementById("bSol"), bReset = document.getElementById("bReset");

  editor = CodeMirror(document.getElementById("ed"), {
    value: drafts[key] != null ? drafts[key] : p.stub,
    mode: "python", lineNumbers: true, indentUnit: 4, indentWithTabs: false, lineWrapping: true,
    extraKeys: {
      Tab: (cm) => cm.replaceSelection("    ", "end"),
      "Ctrl-Enter": () => bRun.click(),
      "Cmd-Enter": () => bRun.click(),
    },
  });
  editor.on("change", () => { drafts[key] = editor.getValue(); });

  const syncSol = () => { bSol.disabled = (fails[key] || 0) < 2 && !isDone(lid, idx); };
  const showHints = () => {
    const n = hintShown[key] || 0;
    document.getElementById("hintArea").innerHTML = n
      ? p.hints.slice(0, n).map((h, i) => `<div class="hintbox">💡 <b>힌트 ${i + 1}</b> ${md(h)}</div>`).join("") : "";
  };
  const showSolution = () => {
    document.getElementById("solArea").innerHTML = `<details class="sol" open><summary>정답 코드와 해설</summary>
      <pre><code>${esc(p.solution)}</code></pre>${md(p.explain ? "**해설**  \n" + p.explain : "")}</details>`;
  };
  showHints(); syncSol();
  if (isDone(lid, idx)) resultArea.innerHTML = `<div class="result ok">✅ 이미 통과한 문제예요.</div>`;

  const busy = (b) => [bRun, bSubmit].forEach((x) => { x.disabled = b; });
  const prepare = async () => { await ensureLesson(lesson, status); applyEarlier(lesson, idx); pyodide.globals.get("figs")(); status(""); };
  const showError = (err, src) => {
    const s = document.createElement("div"); s.className = "bad";
    s.textContent = (src.includes("____") && ((err.startsWith("NameError") && err.includes("____")) || err.startsWith("SyntaxError")))
      ? "❌ 빈칸(____)을 먼저 채워 주세요." : "❌ " + err;
    con.appendChild(s);
  };

  bRun.onclick = async () => {
    busy(true); con.textContent = "";
    try {
      await prepare();
      const [out, err] = pyRun(lid, editor.getValue());
      if (out) printLines(con, out);
      if (err) showError(err, editor.getValue());
      showFigs(con);
      if (!out && !err && !con.querySelector("img")) con.innerHTML = `<span class="dim">(출력 없음) 값을 보려면 print(...)를 쓰세요.</span>`;
    } catch (e) { con.textContent = "엔진 오류: " + e.message; }
    busy(false);
  };

  bSubmit.onclick = async () => {
    busy(true); con.textContent = ""; resultArea.innerHTML = "";
    try {
      await prepare();
      const src = editor.getValue();
      const [out, err] = pyRun(lid, src);
      if (out) printLines(con, out);
      if (err) {
        showError(err, src); fails[key] = (fails[key] || 0) + 1;
        resultArea.innerHTML = `<div class="result bad">코드 실행 중 오류가 났어요. 오류 메시지를 읽고 고쳐 보세요.</div>`;
      } else {
        const [cout, cerr] = pyRun(lid, p.check);
        printLines(con, cout);
        if (cerr) { showError(cerr, ""); }
        showFigs(con);
        const passed = cout.includes("✅") && !cout.includes("❌") && !cerr;
        if (passed) {
          markDone(lid, idx); applied[lid].add(idx);
          resultArea.innerHTML = `<div class="result ok">🎉 정답입니다!</div>`;
          showSolution();
          document.querySelectorAll(".steps a")[idx].classList.add("done");
        } else {
          fails[key] = (fails[key] || 0) + 1;
          resultArea.innerHTML = `<div class="result bad">아직 정답이 아니에요. 힌트를 확인하고 다시 도전해 보세요.</div>`;
        }
      }
    } catch (e) { con.textContent = "엔진 오류: " + e.message; }
    syncSol(); busy(false);
  };

  bHint.onclick = () => { hintShown[key] = Math.min(p.hints.length, (hintShown[key] || 0) + 1); showHints(); };
  bSol.onclick = showSolution;
  bReset.onclick = () => { editor.setValue(p.stub); delete drafts[key]; };
}

/* ---------- 라우터 ---------- */
function route() {
  const h = location.hash.replace(/^#\/?/, "");
  const parts = h.split("/");
  window.scrollTo(0, 0);
  if (parts[0] === "t") renderTrack(parts[1]);
  else if (parts[0] === "l") renderLesson(parts[1], parseInt(parts[2] || "0", 10));
  else renderHome();
}

async function main() {
  try {
    const r = await fetch("content.json", { cache: "no-cache" });
    if (!r.ok) throw new Error("HTTP " + r.status);
    CONTENT = await r.json();
  } catch (e) {
    app.innerHTML = `<p class="result bad">문제 데이터를 불러오지 못했어요 (${esc(e.message)}). 파일을 직접 열지 말고 웹 서버로 열어 주세요.</p>`;
    return;
  }
  window.addEventListener("hashchange", route);
  route();
}
main();
})();
