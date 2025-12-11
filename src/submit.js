import { db } from './firebase.js';
import { collection, addDoc, serverTimestamp } from 'firebase/firestore';
import { getLanguageFamiliarity } from './storage.js';

/**
 * Get the user's familiarity rating for a specific language
 * @param {string} language - The programming language name
 * @returns {number|null} - The familiarity rating (1-5) or null if not found
 */
function getFamiliarityForLanguage(language) {
  const allFamiliarity = getLanguageFamiliarity();
  if (!allFamiliarity) return null;
  
  // Try exact match first
  if (allFamiliarity[language] !== undefined) {
    return allFamiliarity[language];
  }
  
  // Try case-insensitive match
  const languageLower = language.toLowerCase();
  for (const [key, value] of Object.entries(allFamiliarity)) {
    if (key.toLowerCase() === languageLower) {
      return value;
    }
  }
  
  return null;
}

/**
 * Submit a question attempt with survey responses
 * @param {string} questionId - The ID of the question
 * @param {string} language - The programming language of the code snippet
 * @param {string} originalCode - The original code shown to the user
 * @param {string} modifiedCode - The code after user modifications
 * @param {number} timeSeconds - Time spent on the question in seconds
 * @param {Object} likertResponses - Object containing likert scale responses
 * @returns {Promise<boolean>} - Whether submission was successful
 */
async function submitAnswer(questionId, language, originalCode, modifiedCode, timeSeconds, likertResponses) {
  try {
    await addDoc(collection(db, 'submissions'), {
      questionId,
      language,
      originalCode,
      modifiedCode,
      timeSeconds,
      likertResponses,
      languageFamiliarity: getFamiliarityForLanguage(language),
      timestamp: serverTimestamp(),
      userAgent: navigator.userAgent
    });
    console.log('Submission successful');
    return true;
  } catch (error) {
    console.error('Error submitting:', error);
    return false;
  }
}

export { submitAnswer };