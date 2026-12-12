(() => {
"use strict";
/* 빅데이터분석기사 실기 시험환경 모방 모드.
   근거: 한국데이터산업진흥원 데이터자격검정 공식 응시 가이드·체험환경(화면 구성, 채점·제출 규칙, 환경 제약).
   문제·데이터는 모두 창작이며 실제 시험 문제가 아니다. */

const app = document.getElementById("app");
const KEY = "pbl:exam:v1";
const PACKAGES = ["numpy", "pandas", "scipy", "scikit-learn"];
const RUN_LIMIT_MS = 60000;
const EARLY_EXIT_MIN = 90;            // 실제 시험: 시작 후 90분(11:30) 전에 퇴실하면 0점
const TYPE_NAME = { 1: "작업형1", 2: "작업형2", 3: "작업형3" };
const FMT_NOTE = { int: "정수", float: "소수", bool: "True/False", str: "문자열" };

let DATA = null;
let S = null;                // 진행 중인 시험 상태 (localStorage에 저장)
let worker = null, ready = null, pending = {}, nextId = 1, statusText = "";
let timerHandle = null;
const OUT = {};              // 문항별 실행/제출 결과 출력(저장하지 않음)
let saveTimer = null, memoTimer = null;

/* ---------- 유틸 ---------- */
const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const md = (t) => (window.marked ? marked.parse(t || "") : esc(t || "").replace(/\n/g, "<br>"));
const $ = (id) => document.getElementById(id);
const pad = (n) => String(n).padStart(2, "0");
const item = (id) => DATA.items[id];
const clock = (ts) => { const d = new Date(ts); return pad(d.getHours()) + ":" + pad(d.getMinutes()) + ":" + pad(d.getSeconds()); };
function fmtRemain(sec) { sec = Math.max(0, sec); const h = Math.floor(sec / 3600), m = Math.floor((sec % 3600) / 60), s = sec % 60; return pad(h) + ":" + pad(m) + ":" + pad(s); }

function loadState() { try { return JSON.parse(localStorage.getItem(KEY) || "null"); } catch (e) { return null; } }
function saveNow() { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) { /* 저장 실패해도 계속 */ } }
function saveSoon() { clearTimeout(saveTimer); saveTimer = setTimeout(saveNow, 300); }
function clearState() { try { localStorage.removeItem(KEY); } catch (e) { /* 무시 */ } S = null; }

/* ---------- 파이썬 워커 ---------- */
function spawnWorker() {
  if (worker) worker.terminate();
  worker = new Worker("exam-worker.js");
  statusText = "파이썬 엔진 준비 중…";
  ready = new Promise((res, rej) => {
    worker.onmessage = (ev) => {
      const m = ev.data;
      if (m.type === "status") { statusText = m.text; const el = $("engine"); if (el) el.textContent = m.text; }
      else if (m.type === "ready") { statusText = ""; const el = $("engine"); if (el) el.textContent = ""; res(true); }
      else if (m.type === "fatal") rej(new Error(m.text));
      else if (m.type === "result") { const p = pending[m.id]; if (p) { delete pending[m.id]; clearTimeout(p.timer); p.resolve(m); } }
    };
    worker.onerror = (e) => rej(new Error(e.message || "워커 오류"));
  });
  ready.catch(() => {});
  worker.postMessage({ cmd: "init", packages: PACKAGES, grader: DATA.grader });
}

async function runCode(it, code, grade) {
  try { await ready; } catch (e) { return { out: "", err: "엔진을 불러오지 못했어요: " + e.message + " (인터넷 연결을 확인하고 새로고침)", files: {}, grade: null }; }
  const files = {};
  for (const f of it.files) files[f] = DATA.datasets[it.dataset][f];
  return new Promise((resolve) => {
    const id = nextId++;
    const timer = setTimeout(() => {
      delete pending[id];
      spawnWorker();       // 강제 취소: 워커를 종료하고 새로 띄운다
      resolve({ timeout: true, out: "", err: "", files: {}, grade: null });
    }, RUN_LIMIT_MS);
    pending[id] = { resolve, timer };
    worker.postMessage({ cmd: "run", id, code, files, grade: grade || null });
  });
}

/* ---------- 답안 검사·채점 ---------- */
function validate(sq, raw) {
  const s = (raw || "").trim();
  if (!s) return { state: "empty" };
  if (/[,;]/.test(s) || (sq.kind !== "str" && /\s/.test(s))) return { state: "multi", msg: "복수 답안은 제출할 수 없습니다. 값 하나만 입력하세요." };
  if (sq.kind === "int") { if (!/^-?\d+$/.test(s)) return { state: "fmt", msg: "입력 형식 오류: 정수(소수점 없이)로 입력하세요." }; }
  else if (sq.kind === "float") {
    const d = sq.decimals;
    const re = new RegExp("^-?\\d+\\.\\d{" + d + "}$");
    if (!re.test(s)) return { state: "fmt", msg: "입력 형식 오류: 소수점 아래 " + d + "자리로 입력하세요. (예: 0." + "0".repeat(Math.max(0, d - 1)) + "1)" };
  } else if (sq.kind === "bool") { if (!/^(True|False)$/.test(s)) return { state: "fmt", msg: "입력 형식 오류: True 또는 False 로 입력하세요." }; }
  return { state: "ok" };
}
function judge(sq, raw) {
  const v = validate(sq, raw);
  if (v.state === "empty") return { status: "empty" };
  if (v.state !== "ok") return { status: "format", msg: v.msg };
  const s = raw.trim();
  let ok;
  if (sq.kind === "int") ok = Number(s) === sq.expected;
  else if (sq.kind === "float") ok = Math.abs(Number(s) - sq.expected) < 0.5 * Math.pow(10, -sq.decimals);
  else if (sq.kind === "bool") ok = (s === "True") === sq.expected;
  else ok = s === String(sq.expected);
  return { status: ok ? "correct" : "wrong" };
}

function computeResult() {
  const items = [];
  let total = 0;
  for (const id of S.itemIds) {
    const it = item(id), q = S.q[id] || {};
    if (it.type === 2) {
      const g = q.t2sub ? q.t2sub.grade : null;
      const got = g ? g.score : 0;
      total += got;
      items.push({ id, got, max: it.points, t2: g, submitted: !!q.t2sub });
    } else {
      const per = it.points / it.subqs.length;
      const rows = it.subqs.map((sq, i) => {
        const ans = q.submitted ? (q.submitted.answers[i] || "") : "";
        const j = q.submitted ? judge(sq, ans) : { status: "none" };
        return { sq, ans, ...j, got: j.status === "correct" ? per : 0 };
      });
      const got = rows.reduce((a, r) => a + r.got, 0);
      total += got;
      items.push({ id, got, max: it.points, rows, submitted: !!q.submitted });
    }
  }
  return { total: Math.round(total * 100) / 100, items };
}

/* ---------- 화면: 랜딩 ---------- */
function renderLanding() {
  document.body.classList.remove("in-exam");
  document.title = "시험 모드 · 빅분기 실기 모의고사";
  const saved = loadState();
  let resume = "";
  if (saved && saved.started && !saved.ended) {
    const left = Math.round(saved.minutes * 60 - (Date.now() - saved.startedAt) / 1000);
    resume = `<div class="warnbox">⏱ 진행 중인 시험이 있어요: <b>${esc(saved.title)}</b> (남은 시간 ${fmtRemain(left)}).
      <button class="primary" id="bResume">이어서 응시</button> <button id="bDrop">포기하고 삭제</button></div>`;
  } else if (saved && saved.ended && saved.result) {
    resume = `<div class="banner">📊 지난 응시 결과: <b>${esc(saved.title)}</b> ${saved.result.total}점 (${saved.result.total >= DATA.meta.pass ? "합격권" : "불합격권"})
      <button id="bLast">결과 다시 보기</button></div>`;
  }
  const cards = DATA.exams.map((e) => `<div class="card"><h3>${esc(e.title)}</h3>
      <p>작업형1 ×3 · 작업형2 ×1 · 작업형3 ×2<br>${e.items.map((i) => esc(item(i).title)).join(" · ")}</p>
      <div class="meta"><button class="primary" data-exam="${e.id}">응시하기</button></div></div>`).join("");
  app.innerHTML = `
    <div class="crumbs"><a href="index.html">홈</a> › 시험 모드</div>
    <h1>🎯 빅분기 실기 시험 모드 (모의고사)</h1>
    <p class="lead">공식 응시 가이드와 체험환경을 따라, 시험 화면·제출 방식·채점 규칙을 최대한 비슷하게 만든 연습용 모의고사입니다.
      힌트·정답 보기·빈칸은 없고, 끝나야 정답과 해설이 열립니다. (개념·힌트가 필요하면 <a href="index.html#/t/bigdata">학습 모드</a>로)</p>
    ${resume}
    <div class="exam-hero">${cards}
      <div class="card"><h3>🎲 랜덤 한 회</h3><p>문제 은행에서 작업형1(서로 다른 데이터 3개)·작업형2·작업형3(2)을 무작위로 뽑습니다.</p>
        <div class="meta"><button class="primary" data-exam="random">랜덤으로 응시</button></div></div></div>
    <h2>시험 구성과 채점</h2>
    <table class="rule-table"><tr><th></th><th>작업형1</th><th>작업형2</th><th>작업형3</th></tr>
      <tr><th>문항·배점</th><td>3문항 × 10점<br>(소문항 배점 합산)</td><td>1문항 × 40점<br>(지표 구간별 5점 단위)</td><td>2문항 × 15점<br>(소문항 배점 합산)</td></tr>
      <tr><th>제출</th><td>풀이 화면에서 풀고, <b>답안 제출 화면</b>에 소문항 순서대로 입력</td><td>코드를 실행해 <code>result.csv</code>(<code>pred</code> 칼럼 1개)를 생성하는 코드를 <b>제출</b></td><td>작업형1과 같음</td></tr>
      <tr><th>0점·감점</th><td>제출 형식 위반, 복수 답안 → 그 소문항 0점<br>코드 부분점수 없음</td><td>지표가 최저 구간 미만, 행 수 불일치 → 0점<br>파일명·칼럼명·칼럼 수 위반 → 각 3점 감점(누적)</td><td>작업형1과 같음</td></tr></table>
    <p>시험 시간 <b>180분</b>, 합계 <b>60점 이상</b> 합격. 실제 시험에서는 시작 후 90분(11:30) 안에 끝내면 0점 처리됩니다(이 연습에서는 종료할 수 있고 결과에 표시).</p>
    <h2>이 환경이 흉내 내는 것</h2>
    <ul>
      <li>자동완성·단축키 없는 단순 편집창, <b>코드 전체 실행</b>(줄 단위 실행 없음), 그래프 출력 없음, 실행 <b>1분 제한</b>(넘으면 강제 취소)</li>
      <li><code>help()</code>, <code>dir()</code> 같은 참고 함수 사용 가능 · 패키지 추가 설치 불가(numpy, pandas, scipy, scikit-learn만)</li>
      <li>풀이 화면과 분리된 <b>답안 제출 화면</b>(입력 형식 오류 안내), 여러 번 제출하면 마지막 답안이 채점, <b>메모장</b>(풀이 화면에서만)</li>
      <li>모형 문항은 난수(SEED)를 고정해야 제출 후 결과가 달라지지 않습니다.</li>
    </ul>
    <p class="status">※ 실제 시험과 다른 점: 파이썬만 지원(R 없음), 브라우저 안에서 실행(Pyodide)이라 속도·라이브러리 버전이 다를 수 있음, 작업형2 채점 정답은 사이트 파일에 들어 있음(양심에 맡김),
      문제는 전부 창작이며 실제 시험의 경향과 다를 수 있습니다. 주소 뒤에 <code>?min=30</code>처럼 붙이면 시험 시간을 바꿀 수 있어요.</p>`;
  app.querySelectorAll("[data-exam]").forEach((b) => { b.onclick = () => renderNotice(b.dataset.exam); });
  if ($("bResume")) $("bResume").onclick = () => { S = saved; boot(); };
  if ($("bDrop")) $("bDrop").onclick = () => { if (confirm("진행 중인 시험을 삭제할까요?")) { clearState(); renderLanding(); } };
  if ($("bLast")) $("bLast").onclick = () => { S = saved; renderResult(); };
}

function pickRandom() {
  const rnd = (a) => a[Math.floor(Math.random() * a.length)];
  const shuf = (a) => a.map((x) => [Math.random(), x]).sort((p, q) => p[0] - q[0]).map((p) => p[1]);
  const cand = shuf(DATA.pool["1"]).sort((a, b) => (item(a).subqs.length < 2) - (item(b).subqs.length < 2));
  const t1 = [], sets = new Set();
  for (const id of cand) { if (sets.has(item(id).set)) continue; sets.add(item(id).set); t1.push(id); if (t1.length === 3) break; }
  return { title: "랜덤 모의고사", ids: [...t1, rnd(DATA.pool["2"]), ...shuf(DATA.pool["3"]).slice(0, 2)] };
}

/* ---------- 화면: 응시자 유의사항 ---------- */
function renderNotice(which) {
  const exam = which === "random" ? pickRandom() : (() => { const e = DATA.exams.find((x) => String(x.id) === String(which)); return { title: e.title, ids: e.items }; })();
  const minutes = Math.max(1, parseInt(new URLSearchParams(location.search).get("min") || DATA.meta.minutes, 10) || DATA.meta.minutes);
  app.innerHTML = `
    <div class="crumbs"><a href="exam.html">시험 모드</a> › ${esc(exam.title)}</div>
    <h1>${esc(exam.title)} — 응시자 유의사항</h1>
    <div class="notice"><ul>
      <li>시험 시간은 <b>${minutes}분</b>입니다. 시작 버튼을 누르면 타이머가 시작되고, 시간이 끝나면 자동으로 종료되어 채점됩니다.</li>
      <li>제1·3유형은 문제 풀이 화면에서 푼 뒤 <b>[답안 제출] 화면</b>에서 소문항 순서대로 값을 입력합니다. 제출 형식(자릿수·반올림·정수)을 지키지 않거나 답을 둘 쓰면 그 소문항은 0점입니다.</li>
      <li>제2유형은 <code>result.csv</code>(칼럼 <code>pred</code> 1개, index 없음, 행 수 = 평가 데이터)를 만드는 코드를 <b>제출</b>합니다. <b>마지막에 제출한 코드</b>로 새로 실행해 만든 CSV가 채점 대상입니다.</li>
      <li>코드는 줄 단위가 아니라 <b>전체 실행</b>하고, 값은 <code>print()</code>로 확인합니다. 실행 시간은 1분으로 제한되고 그래프는 출력되지 않으며 자동완성은 없습니다. 결과를 줄여서 보여 주면 <code>pandas.set_option('display.max_rows', None)</code>을 쓰세요.</li>
      <li>패키지는 numpy, pandas, scipy, scikit-learn만 사용할 수 있습니다. 문제를 풀 때 시험 사이트 밖의 검색·계산기·다른 프로그램은 쓰지 않는 것이 연습입니다.</li>
      <li>실제 시험에서는 시작 후 90분 안에 끝내면 0점 처리됩니다. 이 연습에서는 종료할 수 있지만 결과에 표시됩니다.</li>
      <li>시험이 끝나야 정답과 해설이 열립니다. 진행 상황은 이 브라우저에 저장되어 새로고침해도 이어집니다.</li>
    </ul></div>
    <p><button class="primary btn-start" id="bStart">시험 시작</button> <a href="exam.html">취소</a></p>`;
  $("bStart").onclick = () => {
    S = { title: exam.title, itemIds: exam.ids, minutes, startedAt: Date.now(), started: true, ended: false, cur: 0, tab: "solve", mtab: "left",
          memoOpen: false, memoTab: 0, memoAuto: true, q: {} };
    exam.ids.forEach((id) => { S.q[id] = { code: item(id).starter, answers: item(id).subqs ? item(id).subqs.map(() => "") : [], submitted: null, t2sub: null, lang: "python" }; });
    S.memo = exam.ids.map(() => "");
    saveNow();
    boot();
  };
}

/* ---------- 화면: 시험 ---------- */
function boot() {
  document.body.classList.add("in-exam");
  if (!worker) spawnWorker();
  renderExam();
  clearInterval(timerHandle);
  timerHandle = setInterval(tick, 500);
  tick();
}

function remainSec() { return Math.round(S.minutes * 60 - (Date.now() - S.startedAt) / 1000); }
function tick() {
  if (!S || S.ended) return;
  const r = remainSec();
  const t = $("timer");
  if (t) { t.textContent = fmtRemain(r); t.className = "ex-timer" + (r <= 300 ? " danger" : r <= 900 ? " warn" : ""); }
  if (r <= 0) endExam(true);
}

function submittedCount() { return S.itemIds.filter((id) => { const q = S.q[id]; return item(id).type === 2 ? !!q.t2sub : !!q.submitted; }).length; }

function renderExam() {
  const id = S.itemIds[S.cur], it = item(id), q = S.q[id];
  const isT2 = it.type === 2;
  const navOpen = S.navOpen != null ? S.navOpen : window.innerWidth > 900;
  S.navOpen = navOpen;
  const navHtml = S.itemIds.map((qid, i) => {
    const x = item(qid), done = x.type === 2 ? !!S.q[qid].t2sub : !!S.q[qid].submitted;
    return `<button class="q ${i === S.cur ? "cur" : ""}" data-q="${i}">문제 ${i + 1}. ${esc(x.title)}
      <span class="qs">${TYPE_NAME[x.type]} · ${x.points}점<span class="tag ${done ? "sub" : "nosub"}">${done ? "제출 완료" : "미제출"}</span></span></button>`;
  }).join("");

  const dataTabs = it.files.map((f, i) => `<button data-f="${i}" class="${i === 0 ? "on" : ""}">${esc(f)}</button>`).join("");
  const right = isT2 || S.tab === "solve"
    ? `<div class="ex-tools">
          <select id="lang" title="언어 선택"><option value="python">Python3</option><option value="r">R</option></select>
          <button id="bInit">초기화</button><button id="bSave">저장</button>
          <button class="run" id="bRun">▶ 실행</button>
          ${isT2 ? `<button class="primary" id="bSubmit2">제출</button>` : ""}
          <button id="bMemo">📝 메모장</button>
          <span class="spacer"></span><span class="status" id="engine">${esc(statusText)}</span>
        </div>
        <div class="ex-editor"><textarea class="code" id="code" spellcheck="false" autocomplete="off" autocorrect="off" autocapitalize="off" wrap="off"></textarea></div>
        <div class="ex-out"><div class="ex-tabs"><button class="on" data-o="run">실행 결과</button><button data-o="sub">제출 결과</button></div>
          <div class="console" id="con"></div></div>`
    : `<div class="ans-wrap" id="ansWrap"></div>`;

  app.innerHTML = `
  <div class="exam-root">
    <div class="ex-bar">
      <button id="bNav" title="문제 목록">☰</button>
      <span class="ex-title">${esc(S.title)}</span>
      <span class="ex-timer" id="timer">--:--:--</span>
      <span class="ex-submitinfo">제출 ${submittedCount()}/${S.itemIds.length}</span>
      <button class="end" id="bEnd">시험 끝내기</button>
    </div>
    <div class="ex-body">
      <nav class="ex-nav ${navOpen ? "" : "collapsed"}" id="nav">${navHtml}</nav>
      <div class="ex-main">
        <div class="ex-mtabs"><button data-m="left" class="${S.mtab === "left" ? "on" : ""}">문제</button><button data-m="right" class="${S.mtab === "right" ? "on" : ""}">${isT2 ? "코드" : (S.tab === "solve" ? "코드" : "답안")}</button></div>
        <div class="ex-cols ${S.mtab === "left" ? "show-left" : "show-right"}">
          <section class="ex-left">
            <h2>문제 ${S.cur + 1}. ${esc(it.title)}</h2>
            <div class="meta">${TYPE_NAME[it.type]} · 배점 ${it.points}점${it.type === 2 ? "" : " · 소문항 " + it.subqs.length + "개"}</div>
            <div class="instr">${md(it.statement)}</div>
            ${it.type === 2 ? "" : `<p class="status">풀이는 이 화면에서, <b>답은 [답안 제출] 탭</b>에 소문항 순서대로 입력하세요.</p>`}
            <h3>데이터 세트 확인</h3>
            <div class="dtabs">${dataTabs}</div>
            <div class="dprev" id="dprev"></div>
            <p class="status">실제 환경처럼 <code>data/파일명.csv</code> 경로로 읽습니다. 미리보기는 위쪽 일부입니다.
              <a href="#" id="dl">CSV 내려받기</a></p>
          </section>
          <section class="ex-right">
            ${isT2 ? "" : `<div class="ex-tabs"><button data-t="solve" class="${S.tab === "solve" ? "on" : ""}">문제 풀이</button><button data-t="answer" class="${S.tab === "answer" ? "on" : ""}">답안 제출</button></div>`}
            ${right}
          </section>
        </div>
        <div class="ex-foot"><button id="bPrev" ${S.cur === 0 ? "disabled" : ""}>← 이전 문제</button><button id="bNext" ${S.cur === S.itemIds.length - 1 ? "disabled" : ""}>다음 문제 →</button></div>
      </div>
    </div>
    <div id="memoHost"></div>
  </div>`;

  /* 공통 */
  $("bNav").onclick = () => { S.navOpen = !S.navOpen; $("nav").classList.toggle("collapsed", !S.navOpen); };
  app.querySelectorAll("button.q").forEach((b) => { b.onclick = () => go(parseInt(b.dataset.q, 10)); });
  $("bPrev").onclick = () => go(S.cur - 1);
  $("bNext").onclick = () => go(S.cur + 1);
  $("bEnd").onclick = () => confirmEnd();
  app.querySelectorAll(".ex-mtabs button").forEach((b) => { b.onclick = () => { S.mtab = b.dataset.m; renderExam(); }; });
  app.querySelectorAll(".ex-right > .ex-tabs button").forEach((b) => { b.onclick = () => { S.tab = b.dataset.t; renderExam(); }; });
  setupData(it);
  renderMemo();
  tick();

  if (isT2 || S.tab === "solve") setupSolve(id, it, q, isT2);
  else setupAnswer(id, it, q);
}

function go(i) {
  if (i < 0 || i >= S.itemIds.length) return;
  S.cur = i; S.tab = "solve"; S.mtab = "left";
  if (S.memoAuto) S.memoTab = i;
  if (window.innerWidth <= 900) S.navOpen = false;
  saveSoon();
  renderExam();
  window.scrollTo(0, 0);
}

/* 데이터 미리보기 */
function parseCsv(text, maxRows) {
  const rows = []; let row = [], cell = "", q = false;
  for (let i = 0; i < text.length && rows.length <= maxRows; i++) {
    const c = text[i];
    if (q) { if (c === '"') { if (text[i + 1] === '"') { cell += '"'; i++; } else q = false; } else cell += c; }
    else if (c === '"') q = true;
    else if (c === ",") { row.push(cell); cell = ""; }
    else if (c === "\n") { row.push(cell); rows.push(row); row = []; cell = ""; }
    else if (c !== "\r") cell += c;
  }
  if (cell || row.length) { row.push(cell); rows.push(row); }
  return rows;
}
function setupData(it) {
  const show = (i) => {
    const name = it.files[i], text = DATA.datasets[it.dataset][name];
    const rows = parseCsv(text, 9), nrows = text.trim().split("\n").length - 1;
    $("dprev").innerHTML = `<table><thead><tr>${rows[0].map((c) => `<th>${esc(c)}</th>`).join("")}</tr></thead><tbody>${rows.slice(1, 9).map((r) => `<tr>${r.map((c) => `<td>${esc(c)}</td>`).join("")}</tr>`).join("")}</tbody></table>`;
    $("dprev").dataset.cap = name + " · 전체 " + nrows + "행";
    app.querySelectorAll(".dtabs button").forEach((b, k) => b.classList.toggle("on", k === i));
    $("dl").onclick = (e) => { e.preventDefault(); const a = document.createElement("a"); a.href = URL.createObjectURL(new Blob([text], { type: "text/csv;charset=utf-8" })); a.download = name; a.click(); };
    $("dl").textContent = name + " 내려받기 (전체 " + nrows + "행)";
  };
  app.querySelectorAll(".dtabs button").forEach((b) => { b.onclick = () => show(parseInt(b.dataset.f, 10)); });
  show(0);
}

/* 풀이 화면 */
function setupSolve(id, it, q, isT2) {
  const ta = $("code"), con = $("con");
  ta.value = q.code;
  ta.oninput = () => { q.code = ta.value; saveSoon(); };
  ta.onkeydown = (e) => {   // 자동완성·단축키는 없고, Tab 들여쓰기와 이전 줄 들여쓰기 유지만 한다
    if (e.key === "Tab") {
      e.preventDefault();
      const s = ta.selectionStart, en = ta.selectionEnd;
      ta.setRangeText("    ", s, en, "end"); q.code = ta.value; saveSoon();
    } else if (e.key === "Enter" && !e.isComposing) {
      const s = ta.selectionStart, line = ta.value.slice(0, s).split("\n").pop();
      let ind = (line.match(/^[ \t]*/) || [""])[0];
      if (/:\s*$/.test(line)) ind += "    ";
      if (ind) { e.preventDefault(); ta.setRangeText("\n" + ind, s, ta.selectionEnd, "end"); q.code = ta.value; saveSoon(); }
    }
  };
  const o = OUT[id] = OUT[id] || { run: "▶ 코드를 작성하고 [실행]을 누르세요. (코드 전체가 실행됩니다)", sub: "제출 결과가 여기에 표시됩니다.", showing: "run" };
  const paint = () => {
    con.textContent = o[o.showing];
    app.querySelectorAll(".ex-out .ex-tabs button").forEach((b) => b.classList.toggle("on", b.dataset.o === o.showing));
  };
  app.querySelectorAll(".ex-out .ex-tabs button").forEach((b) => { b.onclick = () => { o.showing = b.dataset.o; paint(); }; });
  paint();

  $("lang").value = q.lang || "python";
  $("lang").onchange = () => {
    if ($("lang").value === "r") {
      $("lang").value = "python";
      o.run = "이 연습 사이트는 Python만 지원합니다. (실제 시험은 문제마다 R/Python을 고를 수 있어요. R로 풀려면 RStudio 등에서 따로 연습하세요.)";
      o.showing = "run"; paint();
    }
  };
  $("bInit").onclick = () => { if (confirm("작성 중인 코드를 모두 지우고 기본 코드로 돌아갑니다. 계속할까요?")) { q.code = it.starter; ta.value = it.starter; saveSoon(); } };
  $("bSave").onclick = () => { q.code = ta.value; saveNow(); o.run += "\n[저장됨 " + clock(Date.now()) + "]"; if (o.showing === "run") paint(); };
  $("bMemo").onclick = () => { S.memoOpen = !S.memoOpen; saveSoon(); renderMemo(); };

  const busy = (b) => { $("bRun").disabled = b; if ($("bSubmit2")) $("bSubmit2").disabled = b; };
  const fmtOut = (r) => {
    if (r.timeout) return "⏱ 실행 시간이 1분을 넘어 강제 취소되었습니다. 코드를 줄이거나 모형을 가볍게 하세요. (실제 시험도 1분 제한입니다)";
    let t = r.out || "";
    if (r.err) {
      let e = r.err;
      if (/matplotlib/.test(e) && /ModuleNotFound|No module/.test(e)) e = "그래프(matplotlib) 기능은 시험환경에서 제공되지 않습니다. 값은 print()로 확인하세요.\n" + e;
      t += (t && !t.endsWith("\n") ? "\n" : "") + "❌ " + e;
    }
    const mk = Object.keys(r.files || {});
    if (mk.length) t += (t ? "\n" : "") + "[생성된 파일] " + mk.map((k) => k + " (" + r.files[k] + "자)").join(", ");
    return t || "(출력 없음) 값을 보려면 print(...)를 쓰세요.";
  };
  $("bRun").onclick = async () => {
    q.code = ta.value; busy(true); o.showing = "run"; o.run = "▶ 실행 중… (최대 60초)" + (statusText ? "\n" + statusText : ""); paint();
    const r = await runCode(it, q.code, null);
    o.run = fmtOut(r); paint(); busy(false);
  };
  if (isT2) {
    $("bSubmit2").onclick = async () => {
      q.code = ta.value; busy(true); o.showing = "sub"; o.sub = "제출 코드를 처음부터 새로 실행하는 중… (최대 60초)"; paint();
      const t = it.t2;
      const g = { filename: t.filename, spec: { column: t.column, metric: t.metric, higher_better: t.higher_better }, tiers: t.tiers, answer: t.answer, nrows: t.nrows };
      const r = await runCode(it, q.code, g);
      if (r.timeout) o.sub = "⏱ 실행이 1분을 넘어 제출되지 않았습니다. 코드를 가볍게 줄여서 다시 제출하세요.";
      else if (!r.grade) o.sub = "제출하지 못했습니다. " + (r.err || "엔진 오류") + "\n잠시 뒤 다시 제출해 보세요.";
      else {
        q.t2sub = { at: Date.now(), grade: r.grade, code: q.code, err: r.err };
        saveNow();
        o.sub = "✅ 제출 완료 (" + clock(Date.now()) + ")\n마지막에 제출한 코드로 만든 result.csv가 채점 대상입니다. 점수와 감점 내역은 시험 종료 후 공개됩니다." +
          (r.err ? "\n\n[실행 중 오류]\n" + r.err : "") + (r.out ? "\n\n[출력]\n" + r.out : "");
        const t = app.querySelector(".ex-submitinfo"); if (t) t.textContent = "제출 " + submittedCount() + "/" + S.itemIds.length;
        const nb = app.querySelector('button.q.cur .tag'); if (nb) { nb.className = "tag sub"; nb.textContent = "제출 완료"; }
      }
      paint(); busy(false);
    };
  }
}

/* 답안 제출 화면 (제1·3유형) */
function setupAnswer(id, it, q) {
  const w = $("ansWrap");
  const sub = q.submitted;
  w.innerHTML = `<h3 style="margin-top:0">답안 제출 — ${esc(it.title)}</h3>
    <p class="status">소문항 순서대로 <b>값만</b> 입력하세요. 제출 형식에 맞지 않으면 오류 메시지가 표시되고, 형식 위반·복수 답안은 0점입니다. 여러 번 제출할 수 있고 마지막 답안이 채점됩니다.</p>` +
    it.subqs.map((sq, i) => `<div class="ans-row"><label for="a${i}">${esc(sq.label)}</label>
      <span class="fmt">제출 형식: ${esc(sq.format)}</span>
      <input id="a${i}" autocomplete="off" spellcheck="false" value="${esc((q.answers[i]) || "")}"><div class="err" id="e${i}"></div></div>`).join("") +
    `<button class="primary" id="bAns">제출</button><span class="ans-done" id="ansDone">${sub ? "제출 완료 (" + clock(sub.at) + ")" : ""}</span>
     <p class="status">메모장은 풀이 화면에서만 열 수 있습니다.</p>`;
  const check = (i) => {
    const v = validate(it.subqs[i], q.answers[i]);
    $("e" + i).textContent = v.msg || "";
    $("a" + i).classList.toggle("bad", !!v.msg);
    return v;
  };
  it.subqs.forEach((sq, i) => {
    $("a" + i).oninput = (e) => { q.answers[i] = e.target.value; check(i); saveSoon(); $("ansDone").textContent = ""; };
    check(i);
  });
  $("bAns").onclick = () => {
    const bad = it.subqs.map((sq, i) => validate(sq, q.answers[i])).filter((v) => v.msg).length;
    if (bad && !confirm("입력 형식 오류가 " + bad + "개 있습니다. 형식 위반은 0점 처리돼요. 그래도 제출할까요?")) return;
    q.submitted = { at: Date.now(), answers: q.answers.slice() };
    saveNow();
    $("ansDone").textContent = "제출 완료 (" + clock(q.submitted.at) + ")";
    const t = app.querySelector(".ex-submitinfo"); if (t) t.textContent = "제출 " + submittedCount() + "/" + S.itemIds.length;
    const nb = app.querySelector("button.q.cur .tag"); if (nb) { nb.className = "tag sub"; nb.textContent = "제출 완료"; }
  };
}

/* 메모장 */
function renderMemo() {
  const host = $("memoHost");
  if (!S.memoOpen || (S.tab !== "solve" && item(S.itemIds[S.cur]).type !== 2)) { host.innerHTML = ""; return; }
  const tabs = S.itemIds.map((_, i) => `<button data-mt="${i}" class="${i === S.memoTab ? "on" : ""}">문제${i + 1}</button>`).join("");
  host.innerHTML = `<div class="memo"><div class="mh">📝 메모장 <span style="flex:1"></span>
      <label style="font-weight:400"><input type="checkbox" id="mAuto" ${S.memoAuto ? "checked" : ""}> 문제탭 자동 이동</label><button id="mClose" style="padding:0 8px">✕</button></div>
    <div class="mt">${tabs}</div><textarea id="mTxt" placeholder="계산 과정, 풀이 순서 등을 적어 두세요."></textarea>
    <div class="mf"><span>입력 후 1초 안에 자동 저장</span><span id="mSaved"></span></div></div>`;
  $("mTxt").value = S.memo[S.memoTab] || "";
  $("mTxt").oninput = (e) => {
    S.memo[S.memoTab] = e.target.value; $("mSaved").textContent = "";
    clearTimeout(memoTimer); memoTimer = setTimeout(() => { saveNow(); const m = $("mSaved"); if (m) m.textContent = "저장 완료"; }, 1000);
  };
  host.querySelectorAll("[data-mt]").forEach((b) => { b.onclick = () => { S.memoTab = parseInt(b.dataset.mt, 10); renderMemo(); }; });
  $("mAuto").onchange = (e) => { S.memoAuto = e.target.checked; saveSoon(); };
  $("mClose").onclick = () => { S.memoOpen = false; saveSoon(); renderMemo(); };
}

/* ---------- 종료·결과 ---------- */
function confirmEnd() {
  const n = submittedCount(), tot = S.itemIds.length;
  const elapsedMin = (Date.now() - S.startedAt) / 60000;
  const early = elapsedMin < Math.min(EARLY_EXIT_MIN, S.minutes * 0.5);
  const bg = document.createElement("div");
  bg.className = "modal-bg";
  bg.innerHTML = `<div class="modal"><h3>시험을 끝낼까요?</h3>
    <p>제출 <b>${n}</b>문항 / 미제출 <b>${tot - n}</b>문항입니다. 종료 후에는 답안을 제출할 수 없습니다.</p>
    ${early ? `<div class="warnbox">실제 시험에서는 시작 후 90분(11:30) 안에 퇴실하면 <b>0점</b> 처리됩니다. 연습이므로 종료할 수 있지만 결과에 표시돼요.</div>` : ""}
    <div class="row"><button id="mNo">계속 풀기</button><button class="primary" id="mYes">시험 끝내기</button></div></div>`;
  document.body.appendChild(bg);
  bg.querySelector("#mNo").onclick = () => bg.remove();
  bg.querySelector("#mYes").onclick = () => { bg.remove(); endExam(false); };
}

function endExam(timeUp) {
  if (!S || S.ended) return;
  clearInterval(timerHandle);
  if (worker) { worker.terminate(); worker = null; }
  const elapsedMin = Math.min(S.minutes, (Date.now() - S.startedAt) / 60000);
  S.ended = true; S.endedAt = Date.now(); S.timeUp = !!timeUp;
  S.early = !timeUp && elapsedMin < EARLY_EXIT_MIN && S.minutes >= 90;
  S.result = computeResult();
  saveNow();
  renderResult();
}

function renderResult() {
  document.body.classList.remove("in-exam");
  document.title = "채점 결과 · 시험 모드";
  const r = S.result || computeResult();
  const pass = r.total >= DATA.meta.pass;
  const used = Math.round(((S.endedAt || Date.now()) - S.startedAt) / 60000);
  const blocks = r.items.map((x, n) => {
    const it = item(x.id);
    let body = "";
    if (it.type === 2) {
      const g = x.t2;
      if (!x.submitted) body = `<p class="bad-t">제출하지 않았습니다. 0점</p>`;
      else {
        body = `<table class="res-table"><tr><th>평가지표(${esc(it.t2.metric.toUpperCase())})</th><td>${g && g.metric != null ? g.metric.toFixed(4) : "-"}</td></tr>
          <tr><th>구간 점수</th><td>${g ? g.tier : 0} / ${it.points}점</td></tr>
          <tr><th>감점·사유</th><td>${g && g.notes.length ? g.notes.map(esc).join("<br>") : "없음"}</td></tr>
          <tr><th>최종 점수</th><td><b>${x.got}점</b></td></tr></table>`;
        if (x.t2 && x.t2.deduct) body += "";
      }
    } else {
      body = `<table class="res-table"><tr><th>소문항</th><th>내 답안</th><th>정답</th><th>결과</th></tr>` + x.rows.map((rw) => {
        let res;
        if (rw.status === "correct") res = `<span class="ok-t">정답 +${Math.round(rw.got * 100) / 100}점</span>`;
        else if (rw.status === "format") res = `<span class="bad-t">제출 형식 위반 · 0점</span><br><span class="status">${esc(rw.msg || "")}</span>`;
        else if (rw.status === "wrong") res = `<span class="bad-t">오답 · 0점</span>`;
        else if (rw.status === "empty") res = `<span class="bad-t">미입력 · 0점</span>`;
        else res = `<span class="bad-t">미제출 · 0점</span>`;
        return `<tr><td>${esc(rw.sq.label)}<br><span class="status">${esc(rw.sq.format)}</span></td><td><code>${esc(rw.ans || "—")}</code></td><td><code>${esc(typeof rw.sq.expected === "boolean" ? (rw.sq.expected ? "True" : "False") : String(rw.sq.expected))}</code></td><td>${res}</td></tr>`;
      }).join("") + `</table>`;
    }
    return `<div class="res-item"><h3>문제 ${n + 1}. ${esc(it.title)} <span class="badge">${TYPE_NAME[it.type]}</span> — ${Math.round(x.got * 100) / 100} / ${x.max}점</h3>${body}
      <details class="sol"><summary>정답 코드와 해설</summary><pre><code>${esc(it.solution)}</code></pre>${md(it.explain ? "**해설**  \n" + it.explain : "")}</details></div>`;
  }).join("");
  app.innerHTML = `
    <div class="crumbs"><a href="exam.html">시험 모드</a> › ${esc(S.title)} › 결과</div>
    <h1>채점 결과</h1>
    <div class="notice"><div class="score-big ${pass ? "pass" : "fail"}">${r.total} <span style="font-size:20px">/ 100점</span></div>
      <p><b class="${pass ? "pass" : "fail"}">${pass ? "합격 기준(60점) 이상" : "합격 기준(60점) 미만"}</b> · 소요 ${used}분 / ${S.minutes}분${S.timeUp ? " · 시간 종료로 자동 제출" : ""}</p>
      ${S.early ? `<div class="warnbox">⚠ 시작 후 90분 안에 종료했습니다. 실제 시험이라면 11:30 전 퇴실로 <b>0점 처리</b>됩니다.</div>` : ""}</div>
    ${blocks}
    <p><button class="primary" id="bAgain">다른 회차 풀기</button> <a href="index.html#/t/bigdata">학습 모드로 개념 복습</a></p>`;
  $("bAgain").onclick = () => { clearState(); renderLanding(); };
  window.scrollTo(0, 0);
}

/* ---------- 시작 ---------- */
async function main() {
  try {
    const r = await fetch("exam.json", { cache: "no-cache" });
    if (!r.ok) throw new Error("HTTP " + r.status);
    DATA = await r.json();
  } catch (e) {
    app.innerHTML = `<p class="result bad">시험 데이터를 불러오지 못했어요 (${esc(e.message)}). 파일을 직접 열지 말고 웹 서버로 열어 주세요.</p>`;
    return;
  }
  const saved = loadState();
  if (saved && saved.started && !saved.ended) {
    S = saved;
    if (remainSec() <= 0) { endExam(true); return; }
    renderLanding();           // 이어서 응시할지 랜딩에서 고른다
    return;
  }
  renderLanding();
}
window.__examDebug = () => ({ S, DATA });
main();
})();
