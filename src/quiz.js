import { createEditor, getEditorContent, setEditorContent } from './codeEditor.js';
import { createErrorDisplay } from './errorDisplay.js';
import { getRandomQuestion } from './questions/index.js';
import { db } from './firebase.js';
import { collection, addDoc, serverTimestamp } from 'firebase/firestore';

export class Quiz {
  constructor(editorContainer, errorContainer) {
    this.editorContainer = editorContainer;
    this.errorContainer = errorContainer;
    this.editor = null;
    this.errorDisplay = null;
    this.currentQuestion = null;
    this.originalCode = '';
    this.startTime = null;
  }

  init() {
    this.errorDisplay = createErrorDisplay(this.errorContainer);
    this.loadQuestion();
  }

  loadQuestion() {
    // Get random question
    this.currentQuestion = getRandomQuestion();
    this.originalCode = this.currentQuestion.code;
    this.startTime = Date.now();

    // Destroy old editor if exists
    if (this.editor) {
      this.editor.destroy();
    }

    // Create new editor
    this.editor = createEditor(
      this.editorContainer,
      this.originalCode,
      this.currentQuestion.language,
      true  // dark mode
    );

    // Display error
    this.errorDisplay.setError(this.currentQuestion.error);
  }

  resetCode() {
    setEditorContent(this.editor, this.originalCode);
  }

  async submit(likertRating) {
    const modifiedCode = getEditorContent(this.editor);
    const timeSeconds = (Date.now() - this.startTime) / 1000;

    try {
      await addDoc(collection(db, 'submissions'), {
        questionId: this.currentQuestion.id,
        language: this.currentQuestion.language,
        originalCode: this.originalCode,
        modifiedCode: modifiedCode,
        errorMessage: this.currentQuestion.error,
        timeSeconds: timeSeconds,
        likertRating: likertRating,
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
}