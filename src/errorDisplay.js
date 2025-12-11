import AnsiToHtml from 'ansi-to-html';

/// To convert raw text with ansi sequences to colored text
const converter = new AnsiToHtml({
  fg: '#d4d4d4',
  bg: '#1e1e1e',
  newline: true,
  escapeXML: true
});

export function createErrorDisplay(container) {
  return {
    setError(message) {
      const html = converter.toHtml(message);
      container.innerHTML = html;
    },
    clear() {
      container.innerHTML = '';
    }
  };
}