import { EditorState } from '@codemirror/state';
import { EditorView, keymap, lineNumbers, highlightActiveLineGutter, highlightSpecialChars, drawSelection, highlightActiveLine } from '@codemirror/view';
import { defaultKeymap, history, historyKeymap } from '@codemirror/commands';
import { javascript } from '@codemirror/lang-javascript';
import { python } from '@codemirror/lang-python';
import { java } from '@codemirror/lang-java';
import { cpp } from '@codemirror/lang-cpp';
import { rust } from '@codemirror/legacy-modes/mode/rust';
import { go } from '@codemirror/legacy-modes/mode/go';
import { syntaxHighlighting, defaultHighlightStyle, bracketMatching, StreamLanguage } from '@codemirror/language';
import { oneDark } from '@codemirror/theme-one-dark';

// Map of language names to their extensions
const LANGUAGES = {
  javascript: javascript(),
  python: python(),
  java: java(),
  cpp: cpp(),
  rust: StreamLanguage.define(rust),
  go: StreamLanguage.define(go)
};

/**
 * Creates a CodeMirror editor instance
 * @param {HTMLElement} parent - The DOM element to mount the editor in
 * @param {string} initialCode - The starting code content
 * @param {string} language - The language for syntax highlighting (default: 'javascript')
 * @returns {EditorView} - The editor instance
 */
export function createEditor(parent, initialCode = '', language = 'javascript') {
  const languageExtension = LANGUAGES[language] || LANGUAGES.javascript;
  
  const state = EditorState.create({
    doc: initialCode,
    extensions: [
      lineNumbers(),
      highlightActiveLineGutter(),
      highlightSpecialChars(),
      history(),
      drawSelection(),
      syntaxHighlighting(defaultHighlightStyle),
      bracketMatching(),
      highlightActiveLine(),
      languageExtension,
      keymap.of([
        ...defaultKeymap,
        ...historyKeymap
      ]),
      // oneDark, //dark mode
      EditorView.theme({
        "&": { height: "300px" },
        ".cm-scroller": { overflow: "auto" },
        ".cm-content": { fontFamily: "monospace" }
      })
    ]
  });

  const view = new EditorView({
    state,
    parent
  });

  return view;
}

/// Get the current contents of the editor
export function getEditorContent(editor) {
  return editor.state.doc.toString();
}

/// Set the content of the editor 
export function setEditorContent(editor, content) {
  editor.dispatch({
    changes: {
      from: 0,
      to: editor.state.doc.length,
      insert: content
    }
  });
}

/// Delete the supplied editor
export function destroyEditor(editor) {
  editor.destroy();
}