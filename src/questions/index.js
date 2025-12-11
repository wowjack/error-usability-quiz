// Import all files at once using glob patterns
const metaFiles = import.meta.glob('./*/meta.json', { eager: true });
const codeFiles = import.meta.glob('./*/*code.txt', { eager: true, query: '?raw', import: 'default' });
const errorFiles = import.meta.glob('./*/*error.txt', { eager: true, query: '?raw', import: 'default' });

// Extract question IDs from the file paths
const questionIds = Object.keys(metaFiles).map(path => {
  const match = path.match(/\.\/([^/]+)\//);
  return match ? match[1] : null;
}).filter(Boolean);

// Build questions array
const questions = questionIds.map(id => {
  return {
    ...metaFiles[`./${id}/meta.json`].default,
    code: codeFiles[`./${id}/code.txt`],
    error: errorFiles[`./${id}/error.txt`]
  };
});

export { questions };

export function getQuestionById(id) {
  return questions.find(q => q.id === id);
}

export function getQuestionsByLanguage(language) {
  return questions.filter(q => q.language === language);
}

export function getRandomQuestion() {
  // Get already seen questions from localStorage
  const seenQuestions = JSON.parse(localStorage.getItem('seenQuestions') || '[]');
  
  // Filter out questions that have been seen
  const unseenQuestions = questions.filter(q => !seenQuestions.includes(q.id));
  
  // If all questions have been seen, reset
  if (unseenQuestions.length === 0) {
    localStorage.setItem('seenQuestions', '[]');
    console.log('All questions completed! Resetting...');
    return questions[Math.floor(Math.random() * questions.length)];
  }
  
  // Pick a random unseen question
  const randomQuestion = unseenQuestions[Math.floor(Math.random() * unseenQuestions.length)];
  
  // Mark this question as seen
  seenQuestions.push(randomQuestion.id);
  localStorage.setItem('seenQuestions', JSON.stringify(seenQuestions));
  
  return randomQuestion;
}

export function getQuestionsByDifficulty(difficulty) {
  return questions.filter(q => q.difficulty === difficulty);
}