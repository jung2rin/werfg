
<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>합리적 의심 - 법정 추리 게임</title>

<style>
* { box-sizing: border-box; }

body {
  margin: 0;
  font-family: Arial, sans-serif;
  background: #111827;
  color: #e5e7eb;
  line-height: 1.7;
}

header {
  padding: 35px;
  text-align: center;
  background: #090f1c;
  border-bottom: 1px solid #b9985d;
}

h1 {
  color: #d9bd87;
  font-size: 35px;
  margin: 0;
}

h2 { color: #d9bd87; }

.container {
  max-width: 1000px;
  margin: auto;
  padding: 24px;
}

.card {
  background: #1f2937;
  border: 1px solid #374151;
  border-radius: 12px;
  padding: 24px;
  margin-bottom: 20px;
}

button {
  background: #34465e;
  color: white;
  border: 1px solid #53647c;
  border-radius: 8px;
  padding: 12px 18px;
  margin: 5px;
  cursor: pointer;
  font-size: 15px;
}

button:hover {
  background: #526884;
}

button:disabled {
  opacity: 0.5;
  cursor: default;
}

.choice {
  display: block;
  width: 100%;
  text-align: left;
  margin: 8px 0;
}

.correct {
  background: #14532d;
  border-color: #4ade80;
}

.incorrect {
  background: #7f1d1d;
  border-color: #f87171;
}

.badge {
  display: inline-block;
  background: #3a475a;
  color: #e5e7eb;
  padding: 3px 10px;
  border-radius: 5px;
  font-size: 12px;
}

.evidence {
  border-left: 3px solid #d9bd87;
  padding: 15px;
  background: #293548;
  margin: 15px 0;
}

.notice {
  background: #392f22;
  color: #f5d9a7;
  padding: 15px;
  border-radius: 8px;
}

.feedback {
  background: #293548;
  padding: 15px;
  border-radius: 8px;
  margin-top: 15px;
}

textarea {
  width: 100%;
  min-height: 120px;
  background: #111827;
  color: white;
  border: 1px solid #53647c;
  border-radius: 8px;
  padding: 12px;
  font: inherit;
}

.progress {
  height: 8px;
  background: #374151;
  border-radius: 5px;
  overflow: hidden;
}

.progress-fill {
  height: 100%;
  background: #d9bd87;
  transition: width 0.3s;
}

a { color: #93c5fd; }

footer {
  text-align: center;
  color: #9ca3af;
  font-size: 12px;
  padding: 30px;
}
</style>
</head>

<body>

<header>
  <h1>⚖ 합리적 의심</h1>
  <p>REASONABLE DOUBT</p>
  <span class="badge">법정 추리 시뮬레이션</span>
</header>

<div class="container">

  <div id="navigation"></div>
  <div id="progress"></div>
  <div id="game"></div>

  <div class="card" id="notebook" style="display:none">
    <h3>변호인 추리 노트</h3>
    <textarea id="notes"
      placeholder="확인된 사실, 추정, 의문점 등을 기록하세요."
      oninput="saveNotes()"></textarea>
  </div>

</div>

<footer>
  실제 사건의 공개 보도를 참고한 교육용 게임입니다.
  등장인물, 증거, 증언, 판결은 가상으로 재구성되었습니다.
</footer>

<script>

// ==============================
// 1. 사건 데이터
// ==============================

const cases = [

  {
    title: "CASE 01. 사라진 예약자",
    location: "인천 차이나타운",
    date: "2025년 8월",
    charge: "업무방해 관련 가상 재판",

    story:
      "인천 차이나타운의 식당들이 공무원 사칭 단체 예약과 노쇼로 피해를 입었다고 보도되었다. 공개 기사에서 위조된 공무원 명함이 사용된 것으로 확인되었다. 당신은 가상 재판의 변호인이다.",

    source:
      "https://www.yna.co.kr/amp/view/AKR20250901078800065",

    law:
      "업무방해 관련 쟁점은 업무를 방해하는 행위와 행위자, 고의 등이 증거로 입증되는가이다.",

    evidence: [
      {
        name: "E1. 식당 피해 기록",
        content: "예약이 이행되지 않았고 준비한 식재료가 남았다는 기록이다.",
        limit: "피해 사실을 뒷받침하지만 예약자의 신원을 직접 증명하지는 못한다."
      },
      {
        name: "E2. 기관 확인 회신",
        content: "해당 예약이 기관의 공식 예약 기록에 존재하지 않는다는 회신이다.",
        limit: "공식 소속의 불일치를 보여주지만 행위자를 특정하지는 못한다."
      },
      {
        name: "E3. 예약 기록 검토서",
        content: "예약자 이름과 피고인의 이름이 같지만 실제 기록 작성자는 확인되지 않았다.",
        limit: "이름이 같다고 해서 동일 인물이라고 단정할 수 없다."
      }
    ],

    witnesses: [
      {
        name: "식당 업주",
        statement: "저는 예약 상대가 실제 공무원이라고 믿었습니다.",

        questions: [
          "기관에 소속 여부를 직접 확인하셨습니까?",
          "피고인이 범인이라고 확신하시죠?"
        ],

        correct: 0,

        answer:
          "명함을 보고 믿었습니다. 기관에 직접 확인하지는 않았습니다.",

        psychology: "권위 편향",

        explanation:
          "권위 있는 기관이나 직위가 정보의 신뢰성 판단에 영향을 미치는 현상이다.",

        challenge: "공식 기관의 예약이라는 전제를 검토할 증거는?",

        evidenceAnswer: 1
      },

      {
        name: "기록 검토 담당자",

        statement:
          "예약 기록에 피고인과 같은 이름이 적혀 있었습니다.",

        questions: [
          "이름이 같으니 범인이 확실하죠?",
          "이름 외에 실제 행위자를 확인할 근거가 있습니까?"
        ],

        correct: 1,

        answer:
          "현재 자료만으로 실제 작성자의 신원을 확인하지 못했습니다.",

        psychology: "확증 편향",

        explanation:
          "기존 가설을 지지하는 정보만 받아들이고 반대되는 정보를 간과하는 경향이다.",

        challenge: "예약자의 신원을 특정하기 어렵다는 자료는?",

        evidenceAnswer: 2
      },

      {
        name: "식당 직원",

        statement:
          "예약으로 준비한 식재료가 남았습니다.",

        questions: [
          "직접 관찰한 사실과 다른 사람에게 들은 내용을 구분해 주세요.",
          "피고인이 고의로 피해를 입혔다고 생각합니까?"
        ],

        correct: 0,

        answer:
          "식재료가 남는 것은 직접 봤지만 예약자의 신원은 확인하지 못했습니다.",

        psychology: "출처 기억",

        explanation:
          "어떤 정보를 직접 경험했는지, 다른 사람에게 들었는지 구별하는 기억 능력이다.",

        challenge: "식당의 피해 사실을 뒷받침하는 자료는?",

        evidenceAnswer: 0
      }
    ],

    arguments: [
      "식당에 피해가 발생하지 않았습니다.",
      "피해 사실과 피고인의 행위자 동일성은 별도로 입증되어야 합니다.",
      "의심스러운 문서만으로 피고인의 범행이 확정됩니다."
    ],

    correctArgument: 1,

    verdict:
      "가상 재판에 제출된 기록만으로 피고인이 실제 행위자임을 충분히 입증하기 어렵다고 판단한다."
  },

  {
    title: "CASE 02. 핼러윈의 증언",
    location: "서울 홍대",
    date: "2025년 11월 1일",
    charge: "특수협박 관련 가상 재판",

    story:
      "홍대 인근에서 타인을 위협한 혐의로 한 남성이 경찰 조사를 받았다고 보도되었다. 인명 피해는 발생하지 않은 것으로 알려졌다. 당신은 가상 재판에서 증언과 증거의 신뢰도를 검토해야 한다.",

    source:
      "https://www.yna.co.kr/amp/view/AKR20251101031300004",

    law:
      "형법 제284조는 특수협박에 관한 조항이다. 신체적 피해가 발생하지 않았다고 해서 협박의 성립이 자동으로 배제되지는 않는다.",

    evidence: [
      {
        name: "E1. 영상 검토 보고서",
        content: "소란이 있었던 사실은 확인되지만 영상에 음성이 기록되어 있지 않다.",
        limit: "영상만으로 구체적인 발언 내용을 확인할 수 없다."
      },
      {
        name: "E2. 목격자 진술 비교표",
        content: "목격자들은 소란이 있었다는 점에는 동의하지만 직접 들은 내용에 관한 진술 범위는 다르다.",
        limit: "진술 불일치가 곧 거짓말을 의미하지는 않는다."
      },
      {
        name: "E3. 피해 확인 기록",
        content: "신체적 피해가 확인되지 않았다는 기록이다.",
        limit: "신체적 피해가 없다는 사실만으로 위협 여부를 판단할 수 없다."
      }
    ],

    witnesses: [
      {
        name: "현장 목격자",

        statement:
          "소란이 있었던 상황을 기억하고 있습니다.",

        questions: [
          "왜 사실과 다른 진술을 하셨습니까?",
          "직접 들은 내용과 사건 이후 전해 들은 내용을 구분해 주세요."
        ],

        correct: 1,

        answer:
          "정확한 발언 내용은 이후 다른 사람에게 들은 설명과 섞였을 가능성이 있습니다.",

        psychology: "기억의 재구성",

        explanation:
          "인간의 기억은 경험을 그대로 재생하는 것이 아니라 이후의 정보와 결합하여 재구성될 수 있다.",

        challenge: "목격자들의 진술 범위를 비교할 자료는?",

        evidenceAnswer: 1
      },

      {
        name: "영상 검토 담당자",

        statement:
          "영상에서 소란이 있었던 사실을 확인했습니다.",

        questions: [
          "해당 영상으로 구체적인 발언 내용까지 확인할 수 있습니까?",
          "영상에 소란이 있으니 혐의가 입증된 것이죠?"
        ],

        correct: 0,

        answer:
          "음성이 기록되지 않아 구체적인 발언 내용은 확인할 수 없습니다.",

        psychology: "선택적 주의",

        explanation:
          "눈에 띄는 특정 정보에 집중하면서 다른 중요한 정보나 정보의 부재를 간과할 수 있다.",

        challenge: "영상 기록의 한계를 확인할 증거는?",

        evidenceAnswer: 0
      },

      {
        name: "조사 기록 담당자",

        statement:
          "제출된 기록에서 신체적 피해는 확인되지 않았습니다.",

        questions: [
          "피해가 없으니 협박도 없었다는 뜻입니까?",
          "이 기록은 신체적 피해 여부만 확인한 것입니까?"
        ],

        correct: 1,

        answer:
          "그렇습니다. 위협 여부는 별도의 증거를 검토해야 합니다.",

        psychology: "판단 범위 오류",

        explanation:
          "일부 정보로 그 정보가 직접 증명하지 못하는 별개의 사실까지 결론 내리는 오류이다.",

        challenge: "신체적 피해 여부에 관한 증거는?",

        evidenceAnswer: 2
      }
    ],

    arguments: [
      "신체적 피해가 없으므로 협박은 성립하지 않습니다.",
      "진술이 다르므로 모든 목격자가 거짓말을 했습니다.",
      "위협 여부와 특수협박의 법률적 요건이 증거로 충분히 입증되는지 검토해야 합니다."
    ],

    correctArgument: 2,

    verdict:
      "가상 기록만으로는 공소사실이 합리적인 의심을 배제할 정도로 충분히 증명되었다고 보기 어렵다."
  }

];


// ==============================
// 2. 게임 상태 및 저장
// ==============================

let currentCase = 0;
let stage = 0;
let states = {};

function newState() {
  return {
    reviewed: [],
    answers: {},
    matches: {},
    notes: "",
    confidence: null,
    argument: null
  };
}

try {
  states = JSON.parse(
    localStorage.getItem("courtGame") || "{}"
  );
} catch {
  states = {};
}

cases.forEach((c, i) => {
  if (!states[i]) states[i] = newState();
});

function save() {
  try {
    localStorage.setItem(
      "courtGame",
      JSON.stringify(states)
    );
  } catch {}
}

function getCase() {
  return cases[currentCase];
}

function getState() {
  return states[currentCase];
}

function saveNotes() {
  getState().notes =
    document.getElementById("notes").value;

  save();
}

function selectCase(i) {
  currentCase = i;
  stage = 1;
  render();
}

function goStage(n) {
  stage = n;
  render();
  window.scrollTo(0, 0);
}

function resetCase() {
  if (confirm("현재 사건을 초기화하시겠습니까?")) {
    states[currentCase] = newState();
    save();
    goStage(1);
  }
}


// ==============================
// 3. 메인 화면
// ==============================

function renderHome() {

  document.getElementById("navigation").innerHTML = "";
  document.getElementById("progress").innerHTML = "";
  document.getElementById("notebook").style.display = "none";

  document.getElementById("game").innerHTML = `
    <div class="card">
      <h2>당신은 변호사입니다.</h2>

      <p>
        증거를 검토하고 증인의 진술을 분석하여
        합리적인 최후 변론을 진행하십시오.
      </p>

      <div class="notice">
        실제 사건을 참고했지만,
        이후의 증거·증언·판결은 교육용 가상 자료입니다.
      </div>
    </div>

    ${cases.map((c, i) => `
      <div class="card">
        <h2>${c.title}</h2>
        <p>${c.location} | ${c.date}</p>
        <p>${c.charge}</p>
        <button onclick="selectCase(${i})">
          사건 시작
        </button>
      </div>
    `).join("")}
  `;
}


// ==============================
// 4. 사건 진행 화면
// ==============================

function render() {

  if (stage === 0) {
    renderHome();
    return;
  }

  const c = getCase();
  const s = getState();

  document.getElementById("notebook").style.display = "block";
  document.getElementById("notes").value = s.notes;

  const completed =
    s.reviewed.length +
    Object.keys(s.answers).length +
    Object.keys(s.matches).length +
    (s.argument !== null ? 1 : 0);

  const progress = completed * 10;

  document.getElementById("navigation").innerHTML = `
    <button onclick="goStage(0)">사건 목록</button>
    <button onclick="goStage(1)">사건 개요</button>
    <button onclick="goStage(2)">증거 검토</button>
    <button onclick="goStage(3)">증인신문</button>
    <button onclick="goStage(4)">최후 변론</button>
    <button onclick="resetCase()">초기화</button>

    ${s.argument !== null
      ? '<button onclick="goStage(5)">결과 확인</button>'
      : ''}
  `;

  document.getElementById("progress").innerHTML = `
    <p>진행률 ${progress}%</p>
    <div class="progress">
      <div class="progress-fill"
        style="width:${progress}%">
      </div>
    </div>
  `;

  if (stage === 1) renderOverview();
  if (stage === 2) renderEvidence();
  if (stage === 3) renderWitnesses();
  if (stage === 4) renderArgument();
  if (stage === 5) renderResult();
}

function renderOverview() {

  const c = getCase();

  document.getElementById("game").innerHTML = `
    <div class="card">
      <h2>${c.title}</h2>

      <p>사건 장소: ${c.location}</p>
      <p>발생 시기: ${c.date}</p>
      <p>가상 재판 쟁점: ${c.charge}</p>

      <h3>사건 개요</h3>
      <p>${c.story}</p>

      <h3>관련 법률</h3>
      <p>${c.law}</p>

      <a href="${c.source}" target="_blank"
        rel="noopener">
        실제 사건 보도 자료
      </a>

      <p class="notice">
        실제 최종 판결과 증인신문 기록은 확인되지 않았습니다.
        게임 내 자료는 가상입니다.
      </p>

      <button onclick="goStage(2)">
        증거 검토 시작 →
      </button>
    </div>
  `;
}


// ==============================
// 5. 증거 검토
// ==============================

function reviewEvidence(i) {

  const s = getState();

  if (!s.reviewed.includes(i)) {
    s.reviewed.push(i);
  }

  save();
  render();
}

function renderEvidence() {

  const c = getCase();
  const s = getState();

  document.getElementById("game").innerHTML = `
    <h2>증거 보관함</h2>

    ${c.evidence.map((e, i) => `
      <div class="card">

        <span class="badge">가상 증거</span>

        <h3>${e.name}</h3>

        ${s.reviewed.includes(i) ? `
          <div class="evidence">
            ${e.content}
          </div>

          <p><strong>증거의 한계:</strong> ${e.limit}</p>
          <span class="badge">검토 완료</span>
        ` : `
          <button onclick="reviewEvidence(${i})">
            증거 열람
          </button>
        `}
      </div>
    `).join("")}

    <button onclick="goStage(3)"
      ${s.reviewed.length < 3 ? "disabled" : ""}>
      증인신문 진행 →
    </button>
  `;
}


// ==============================
// 6. 증인신문과 증거 연결
// ==============================

function answerQuestion(witness, answer) {

  const s = getState();

  if (s.answers[witness] !== undefined) return;

  s.answers[witness] = answer;

  save();
  render();
}

function matchEvidence(witness, evidence) {

  const s = getState();

  if (s.matches[witness] !== undefined) return;
  if (!s.reviewed.includes(evidence)) return;

  s.matches[witness] = evidence;

  save();
  render();
}

function renderWitnesses() {

  const c = getCase();
  const s = getState();

  document.getElementById("game").innerHTML = `
    <h2>증인신문</h2>

    <p>증인의 진술 범위를 확인할 질문을 선택하세요.</p>

    ${c.witnesses.map((w, i) => {

      const answered = s.answers[i] !== undefined;
      const matched = s.matches[i] !== undefined;

      return `
        <div class="card">

          <span class="badge">가상 증인</span>
          <h3>${w.name}</h3>

          <div class="evidence">
            "${w.statement}"
          </div>

          <h4>어떤 질문을 하시겠습니까?</h4>

          ${w.questions.map((q, j) => `
            <button
              class="choice
              ${answered && s.answers[i] === j
                ? (j === w.correct ? "correct" : "incorrect")
                : ""}"
              onclick="answerQuestion(${i}, ${j})"
              ${answered ? "disabled" : ""}>
              ${q}
            </button>
          `).join("")}

          ${answered ? `

            <div class="feedback">
              <strong>추가 증언</strong>
              <p>${w.answer}</p>
              <strong>인지심리학: ${w.psychology}</strong>
              <p>${w.explanation}</p>
            </div>

            <h4>${w.challenge}</h4>

            ${c.evidence.map((e, j) => `
              <button
                class="choice
                ${matched && s.matches[i] === j
                  ? (j === w.evidenceAnswer
                    ? "correct" : "incorrect")
                  : ""}"
                onclick="matchEvidence(${i}, ${j})"
                ${matched || !s.reviewed.includes(j)
                  ? "disabled" : ""}>
                ${e.name}
              </button>
            `).join("")}

            ${matched ? `
              <div class="feedback">
                ${s.matches[i] === w.evidenceAnswer
                  ? "적절한 증거를 선택했습니다."
                  : "이 질문에는 " +
                    c.evidence[w.evidenceAnswer].name +
                    "이 더 직접적으로 관련됩니다."}
              </div>
            ` : ""}

          ` : ""}
        </div>
      `;

    }).join("")}

    <button onclick="goStage(4)"
      ${!readyForArgument() ? "disabled" : ""}>
      최후 변론 →
    </button>
  `;
}

function readyForArgument() {

  const s = getState();

  return s.reviewed.length === 3 &&
    Object.keys(s.answers).length === 3 &&
    Object.keys(s.matches).length === 3;
}


// ==============================
// 7. 최후 변론 및 확신도
// ==============================

function setConfidence(value) {

  getState().confidence = Number(value);

  document.getElementById("confidenceValue")
    .textContent = value + "%";

  save();
}

function renderArgument() {

  const c = getCase();
  const s = getState();

  if (!readyForArgument()) {

    document.getElementById("game").innerHTML = `
      <div class="card">
        <h2>최후 변론</h2>
        <p>증거 검토 및 증인신문을 먼저 완료하세요.</p>
        <button onclick="goStage(2)">증거 검토</button>
        <button onclick="goStage(3)">증인신문</button>
      </div>
    `;

    return;
  }

  document.getElementById("game").innerHTML = `
    <div class="card">
      <h2>최후 변론</h2>

      <p>
        지금까지 확보한 증거에 근거하여
        가장 타당한 변론을 선택하세요.
      </p>

      <h3>자기 판단 확신도</h3>

      <p>
        자신의 판단이 정확하다고 얼마나 확신합니까?
        <strong id="confidenceValue">
          ${s.confidence === null ? "미선택" : s.confidence + "%"}
        </strong>
      </p>

      <input type="range"
        min="0"
        max="100"
        step="5"
        value="${s.confidence === null ? 50 : s.confidence}"
        oninput="setConfidence(this.value)">

      <p class="notice">
        형사소송법 제307조:
        범죄사실은 합리적인 의심을 배제할 수 있을
        정도로 증명되어야 합니다.
      </p>

      ${c.arguments.map((a, i) => `
        <button class="choice"
          onclick="submitArgument(${i})"
          ${s.argument !== null ? "disabled" : ""}>
          ${a}
        </button>
      `).join("")}

      ${s.argument !== null ? `
        <button onclick="goStage(5)">결과 확인</button>
      ` : ""}

    </div>
  `;
}

function submitArgument(i) {

  const s = getState();

  if (!readyForArgument() || s.argument !== null) return;

  if (s.confidence === null) {
    alert("판단 확신도를 먼저 선택하세요.");
    return;
  }

  s.argument = i;

  save();
  goStage(5);
}


// ==============================
// 8. 판결과 인지심리학 평가
// ==============================

function renderResult() {

  const c = getCase();
  const s = getState();

  if (s.argument === null) {
    goStage(4);
    return;
  }

  let questioningScore = 0;
  let evidenceScore = 0;

  c.witnesses.forEach((w, i) => {

    if (s.answers[i] === w.correct) {
      questioningScore += 10;
    }

    if (s.matches[i] === w.evidenceAnswer) {
      evidenceScore += 10;
    }

  });

  const argumentScore =
    s.argument === c.correctArgument ? 40 : 0;

  const score =
    questioningScore +
    evidenceScore +
    argumentScore;

  const questionAccuracy =
    Math.round(questioningScore / 30 * 100);

  const gap = Math.abs(s.confidence - questionAccuracy);

  document.getElementById("game").innerHTML = `

    <div class="card">
      <h2>⚖ 모의 판결</h2>

      <p>${c.verdict}</p>

      <div class="notice">
        이 결과는 가상의 증거를 토대로 구성된
        교육용 판결입니다. 실제 사건에 대한 판단이 아닙니다.
      </div>
    </div>

    <div class="card">

      <h2>변호인 평가</h2>

      <h1>${score} / 100</h1>

      <p>증인신문: ${questioningScore}/30</p>
      <p>증거 연결: ${evidenceScore}/30</p>
      <p>최후 변론: ${argumentScore}/40</p>

      <div class="progress">
        <div class="progress-fill"
          style="width:${score}%">
        </div>
      </div>

    </div>

    <div class="card">

      <h2>🧠 메타인지 분석</h2>

      <p>자기 보고 판단 확신도: ${s.confidence}%</p>
      <div class="progress">
        <div class="progress-fill"
          style="width:${s.confidence}%">
        </div>
      </div>

      <p>신문 질문 정답률: ${questionAccuracy}%</p>
      <div class="progress">
        <div class="progress-fill"
          style="width:${questionAccuracy}%">
        </div>
      </div>

      <p>두 수치의 차이: ${gap}%p</p>

      <p>
        이 비교는 자기 판단에 대한 성찰을 돕기 위한
        게임 내 참고 지표입니다.
        과학적으로 검증된 심리검사가 아닙니다.
      </p>

    </div>

    <div class="card">

      <h2>인지심리학 피드백</h2>

      ${c.witnesses.map(w => `
        <div class="feedback">
          <strong>${w.psychology}</strong>
          <p>${w.explanation}</p>
        </div>
      `).join("")}

      <button onclick="resetCase()">
        다시 도전
      </button>

      <button onclick="goStage(0)">
        다른 사건 선택
      </button>

    </div>
  `;
}


// ==============================
// 9. 게임 실행
// ==============================

renderHome();

</script>
</body>
</html>
