/**
 * Storage utility for managing quiz data in localStorage
 */

const STORAGE_KEY = 'languageFamiliarity';

/**
 * Check if the language familiarity survey has been completed
 * @returns {boolean}
 */
export function hasCompletedInitialSurvey() {
  return localStorage.getItem(STORAGE_KEY) !== null;
}

/**
 * Get the stored language familiarity data
 * @returns {Object|null} The familiarity data or null if not set
 */
export function getLanguageFamiliarity() {
  const stored = localStorage.getItem(STORAGE_KEY);
  return stored ? JSON.parse(stored) : null;
}

/**
 * Save language familiarity data to localStorage
 * @param {Object} familiarity - Object mapping language names to familiarity ratings
 */
export function saveLanguageFamiliarity(familiarity) {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(familiarity));
}

/**
 * Clear the stored language familiarity (useful for testing)
 */
export function clearLanguageFamiliarity() {
  localStorage.removeItem(STORAGE_KEY);
}