const API_URL = "https://opentdb.com/api.php?amount=10&type=multiple";
const PASS_THRESHOLD = 0.6;
const NEXT_QUESTION_DELAY = 900;

const startScreen = document.getElementById("start-screen");
const quizScreen = document.getElementById("quiz-screen");
const resultsScreen = document.getElementById("results-screen");

const startBtn = document.getElementById("start-btn");
const restartBtn = document.getElementById("restart-btn");
const loadError = document.getElementById("load-error");

const questionCountEl = document.getElementById("question-count");
const timerEl = document.getElementById("timer");
const questionTextEl = document.getElementById("question-text");
const answersEl = document.getElementById("answers");

const resultTitleEl = document.getElementById("result-title");
const resultSummaryEl = document.getElementById("result-summary");
const resultTimeEl = document.getElementById("result-time");
const resultScoreEl = document.getElementById("result-score");

let questions = [];
let currentIndex = 0;
let correctCount = 0;
let startTime = 0;
let timerInterval = null;

function decodeHtml(text) {
  const el = document.createElement("textarea");
  el.innerHTML = text;
  return el.value;
}

function shuffle(array) {
  const copy = [...array];
  for (let i = copy.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    [copy[i], copy[j]] = [copy[j], copy[i]];
  }
  return copy;
}

function showScreen(screen) {
  [startScreen, quizScreen, resultsScreen].forEach((s) => s.classList.add("hidden"));
  screen.classList.remove("hidden");
}

function formatTime(totalSeconds) {
  const minutes = String(Math.floor(totalSeconds / 60)).padStart(2, "0");
  const seconds = String(totalSeconds % 60).padStart(2, "0");
  return `${minutes}:${seconds}`;
}

function startTimer() {
  startTime = Date.now();
  timerEl.textContent = "00:00";
  timerInterval = setInterval(() => {
    const elapsed = Math.floor((Date.now() - startTime) / 1000);
    timerEl.textContent = formatTime(elapsed);
  }, 1000);
}

function stopTimer() {
  clearInterval(timerInterval);
  return Math.floor((Date.now() - startTime) / 1000);
}

async function fetchQuestions() {
  const response = await fetch(API_URL);
  if (!response.ok) {
    throw new Error(`Request failed with status ${response.status}`);
  }
  const data = await response.json();
  if (data.response_code !== 0 || !data.results?.length) {
    throw new Error("No questions returned by the trivia API");
  }
  return data.results.map((item) => ({
    question: decodeHtml(item.question),
    correctAnswer: decodeHtml(item.correct_answer),
    answers: shuffle([...item.incorrect_answers.map(decodeHtml), decodeHtml(item.correct_answer)]),
  }));
}

function renderQuestion() {
  const question = questions[currentIndex];
  questionCountEl.textContent = `Question ${currentIndex + 1} of ${questions.length}`;
  questionTextEl.textContent = question.question;
  answersEl.innerHTML = "";

  question.answers.forEach((answer) => {
    const button = document.createElement("button");
    button.className = "answer-btn";
    button.textContent = answer;
    button.addEventListener("click", () => selectAnswer(button, answer, question.correctAnswer));
    answersEl.appendChild(button);
  });
}

function selectAnswer(selectedButton, selectedAnswer, correctAnswer) {
  const isCorrect = selectedAnswer === correctAnswer;
  if (isCorrect) correctCount++;

  Array.from(answersEl.children).forEach((button) => {
    button.disabled = true;
    if (button.textContent === correctAnswer) {
      button.classList.add("correct");
    } else if (button === selectedButton) {
      button.classList.add("incorrect");
    }
  });

  setTimeout(() => {
    currentIndex++;
    if (currentIndex < questions.length) {
      renderQuestion();
    } else {
      finishQuiz();
    }
  }, NEXT_QUESTION_DELAY);
}

function finishQuiz() {
  const elapsedSeconds = stopTimer();
  const scoreRatio = correctCount / questions.length;
  const passed = scoreRatio >= PASS_THRESHOLD;

  resultTitleEl.textContent = passed ? "You Passed! 🎉" : "You Didn't Pass";
  resultSummaryEl.textContent = passed
    ? "Great job! You know your trivia."
    : `You needed ${Math.ceil(questions.length * PASS_THRESHOLD)} correct answers to pass.`;
  resultTimeEl.textContent = formatTime(elapsedSeconds);
  resultScoreEl.textContent = `${correctCount} / ${questions.length}`;

  showScreen(resultsScreen);
}

async function startQuiz() {
  loadError.classList.add("hidden");
  startBtn.disabled = true;
  startBtn.textContent = "Loading...";

  try {
    questions = await fetchQuestions();
    currentIndex = 0;
    correctCount = 0;
    showScreen(quizScreen);
    startTimer();
    renderQuestion();
  } catch (err) {
    loadError.textContent = `Couldn't load questions: ${err.message}`;
    loadError.classList.remove("hidden");
  } finally {
    startBtn.disabled = false;
    startBtn.textContent = "Start Quiz";
  }
}

function resetQuiz() {
  showScreen(startScreen);
}

startBtn.addEventListener("click", startQuiz);
restartBtn.addEventListener("click", resetQuiz);
