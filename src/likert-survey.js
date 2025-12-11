// Survey question after each code submission

let likertContainer;
let codeControls;
let quizLayout;
let submitButton;
let likertButtons;

let currentResponses = {};
let questionIds = [];
/// Callback to run when the survey is complete
/// Should save to firestore and show next code snippet
let onSubmitCallback = null;


export function initLikertSurvey() {
  likertContainer = document.getElementById('likert-container');
  codeControls = document.getElementById('code-controls');
  quizLayout = document.getElementById('quiz-layout');
  submitButton = document.getElementById('likert-submit-btn');
  
  // Get all likert buttons
  likertButtons = document.querySelectorAll('#likert-questions .likert-btn');
  
  // Get question IDs from the HTML
  const questionElements = document.querySelectorAll('#likert-questions .likert-question');
  questionIds = Array.from(questionElements).map(el => el.dataset.questionId);
  
  setupEventListeners();
}

/// Add click handlers to all likert buttons and the submit button
function setupEventListeners() {
  likertButtons.forEach(btn => {
    btn.addEventListener('click', () => handleButtonClick(btn));
  });
  
  submitButton.addEventListener('click', handleSubmit);
}

/// Handle clicks on likert buttons
function handleButtonClick(btn) {
  const questionId = btn.dataset.question;
  const value = parseInt(btn.dataset.value);
  currentResponses[questionId] = value;  
  const questionContainer = btn.closest('.likert-question');
  questionContainer.querySelectorAll('.likert-btn').forEach(b => {
    b.classList.remove('selected');
  });
  btn.classList.add('selected');
  
  // Check if all questions answered
  checkAllQuestionsAnswered();
}

/// Make sure all the likert questions have been answered
function checkAllQuestionsAnswered() {
  const allAnswered = questionIds.every(id => currentResponses[id] !== undefined);
  submitButton.disabled = !allAnswered;
}


function handleSubmit() {
  // Disable all buttons
  likertButtons.forEach(b => b.disabled = true);
  submitButton.disabled = true;
  
  // Call the submit callback with the responses
  if (onSubmitCallback) {
    onSubmitCallback({ ...currentResponses });
  }
}


export function showLikertSurvey() {
  resetLikertSurvey();
  quizLayout.classList.add('hidden');
  codeControls.classList.add('hidden');
  likertContainer.classList.remove('hidden');
}


export function hideLikertSurvey() {
  likertContainer.classList.add('hidden');
  quizLayout.classList.remove('hidden');
  codeControls.classList.remove('hidden');
}



export function resetLikertSurvey() {
  currentResponses = {};
  
  likertButtons.forEach(btn => {
    btn.classList.remove('selected');
    btn.disabled = false;
  });
  
  submitButton.disabled = true;
}


export function setOnSubmit(callback) {
  onSubmitCallback = callback;
}


