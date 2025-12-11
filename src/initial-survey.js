/**
 * Initial survey module for language familiarity assessment
 */

import { hasCompletedInitialSurvey, saveLanguageFamiliarity } from './storage.js';

// DOM element references
let surveySection;
let quizSection;
let submitButton;
let formElement;

// Track current selections
let currentSelections = {};

/**
 * Initialize the initial survey functionality
 * @param {Function} onComplete - Callback function to run when survey is completed
 */
export function initInitialSurvey(onComplete) {
  surveySection = document.getElementById('initial-survey-section');
  quizSection = document.getElementById('quiz-section');
  submitButton = document.getElementById('initial-survey-submit');
  formElement = document.getElementById('language-familiarity-form');
  
  // Check if survey already completed
  if (hasCompletedInitialSurvey()) {
    showQuizSection();
    if (onComplete) onComplete();
    return;
  }
  
  // Show survey section
  showSurveySection();
  
  // Set up event listeners
  setupEventListeners(onComplete);
}

/**
 * Show the survey section, hide the quiz section
 */
function showSurveySection() {
  surveySection.classList.remove('hidden');
  quizSection.classList.add('hidden');
}

/**
 * Show the quiz section, hide the survey section
 */
function showQuizSection() {
  surveySection.classList.add('hidden');
  quizSection.classList.remove('hidden');
}

/**
 * Set up event listeners for the survey form
 * @param {Function} onComplete - Callback function to run when survey is completed
 */
function setupEventListeners(onComplete) {
  // Listen for button clicks
  const allButtons = formElement.querySelectorAll('.familiarity-btn');
  allButtons.forEach(btn => {
    btn.addEventListener('click', () => handleButtonClick(btn));
  });
  
  // Handle submit button click
  submitButton.addEventListener('click', () => {
    handleSubmit(onComplete);
  });
}

/**
 * Handle clicking a familiarity button
 * @param {HTMLElement} btn - The clicked button
 */
function handleButtonClick(btn) {
  const language = btn.dataset.language;
  const value = parseInt(btn.dataset.value);
  
  // Store the selection
  currentSelections[language] = value;
  
  // Update visual state - remove selected from siblings, add to this one
  const languageRow = btn.closest('.language-row');
  languageRow.querySelectorAll('.familiarity-btn').forEach(b => {
    b.classList.remove('selected');
  });
  btn.classList.add('selected');
  
  // Check if all languages have been rated
  checkSurveyComplete();
}

/**
 * Check if all languages have been rated and enable/disable submit button
 */
function checkSurveyComplete() {
  const languageRows = formElement.querySelectorAll('.language-row');
  const allAnswered = Array.from(languageRows).every(row => {
    const language = row.dataset.language;
    return currentSelections[language] !== undefined;
  });
  
  submitButton.disabled = !allAnswered;
}

/**
 * Handle survey form submission
 * @param {Function} onComplete - Callback function to run when survey is completed
 */
function handleSubmit(onComplete) {
  // Save to localStorage
  saveLanguageFamiliarity(currentSelections);
  
  // Show quiz section
  showQuizSection();
  
  // Call completion callback
  if (onComplete) onComplete();
}