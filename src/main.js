import { Quiz } from './quiz.js';
import { initInitialSurvey } from './initial-survey.js';
import { initLikertSurvey, showLikertSurvey, hideLikertSurvey, setOnSubmit } from './likert-survey.js';
import { submitAnswer } from './submit.js';
import { getEditorContent } from './codeEditor.js';

let quiz;
let resetBtn;
let submitBtn;
let successMessage;

let codingTimeSeconds;
let modifiedCode;

// Initialize when page loads
document.addEventListener('DOMContentLoaded', () => {
  resetBtn = document.getElementById('reset-btn');
  submitBtn = document.getElementById('submit-btn');
  successMessage = document.getElementById('success-message');
  
  // Set up the initial survey, set up the quiz when the survey is completed
  initInitialSurvey(initializeQuiz);
});


function initializeQuiz() {
  const editorContainer = document.getElementById('editor-container');
  const errorContainer = document.getElementById('error-container');
  
  quiz = new Quiz(editorContainer, errorContainer);
  quiz.init();
  
  initLikertSurvey();
  setupButtons();
}


/// Set up button handlers for the quiz and likert survey
function setupButtons() {
  resetBtn.addEventListener('click', () => {
    quiz.resetCode();
  });
  
  submitBtn.addEventListener('click', () => {
    codingTimeSeconds = (Date.now() - quiz.startTime) / 1000;
    modifiedCode = getEditorContent(quiz.editor);
    
    showLikertSurvey();
  });
  
  setOnSubmit(handleLikertSubmit);
}


async function handleLikertSubmit(likertResponses) {
  hideLikertSurvey();
  showSuccessMessage();
  
  submitAnswer(
    quiz.currentQuestion.id,
    quiz.currentQuestion.language,
    quiz.originalCode,
    modifiedCode,
    codingTimeSeconds,
    likertResponses
  ).catch(err => {
    console.error('Background submission failed:', err);
  });
  
  // After 1 second, hide success and show next question
  setTimeout(() => {
    hideSuccessMessage();
    hideLikertSurvey();
    quiz.loadQuestion();
  }, 1000);
}

function showSuccessMessage() {
  successMessage.classList.remove('hidden');
}

function hideSuccessMessage() {
  successMessage.classList.add('hidden');
}