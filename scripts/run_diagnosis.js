const fs = require('fs');

const html = fs.readFileSync('index.html', 'utf8');

// Build an element mock that supports chained properties
function makeElement(tag, id) {
  return {
    id: id || '',
    tagName: (tag || 'div').toUpperCase(),
    style: {},
    classList: { add: () => {}, remove: () => {}, toggle: () => {}, contains: () => false },
    setAttribute: () => {},
    getAttribute: () => '',
    removeAttribute: () => {},
    appendChild: (c) => c,
    removeChild: (c) => c,
    insertBefore: (c) => c,
    insertAdjacentElement: () => {},
    insertAdjacentHTML: () => {},
    addEventListener: () => {},
    removeEventListener: () => {},
    focus: () => {},
    blur: () => {},
    click: () => {},
    contains: () => false,
    querySelector: () => null,
    querySelectorAll: () => [],
    closest: () => null,
    children: [],
    dataset: {},
    innerHTML: '',
    innerText: '',
    textContent: '',
    value: ''
  };
}

const elements = {};
// Pre-populate elements with known ids from html
const idMatches = html.matchAll(/id=["']([a-zA-Z0-9_\-]+)["']/g);
for (const m of idMatches) {
  elements[m[1]] = makeElement('div', m[1]);
}

global.window = global; global.window.addEventListener = () => {};
global.window.location = { hash: '', search: '', pathname: '/', origin: 'http://localhost:8080' };
global.document = {
  getElementById: (id) => elements[id] || (elements[id] = makeElement('div', id)),
  querySelector: (sel) => {
    if (sel.startsWith('#')) return elements[sel.slice(1)] || (elements[sel.slice(1)] = makeElement('div', sel.slice(1)));
    return makeElement('div');
  },
  querySelectorAll: () => [],
  addEventListener: () => {},
  removeEventListener: () => {},
  createElement: (tag) => makeElement(tag),
  createDocumentFragment: () => makeElement('div'),
  body: makeElement('body', 'body')
};
global.localStorage = {
  _data: {},
  getItem: (k) => global.localStorage._data[k] || null,
  setItem: (k, v) => { global.localStorage._data[k] = String(v); },
  removeItem: (k) => { delete global.localStorage._data[k]; },
  clear: () => { global.localStorage._data = {}; }
};
global.navigator = { userAgent: 'node', clipboard: { writeText: async () => {} } };
global.AudioContext = function() {
  return {
    createOscillator: () => ({ connect: () => {}, start: () => {}, stop: () => {}, frequency: { setValueAtTime: () => {} } }),
    createGain: () => ({ connect: () => {}, gain: { setValueAtTime: () => {}, exponentialRampToValueAtTime: () => {} } }),
    destination: {},
    currentTime: 0
  };
};

const scriptMatch = html.match(/<script>([\s\S]*?)<\/script>/);
try {
  eval(scriptMatch[1]);
  console.log("SUCCESS: Script parsed and initialized without throwing!");
  if (global.SolluBill && global.SolluBill.runAllTests) {
    const results = global.SolluBill.runAllTests();
    console.log(`Ran ${results.length} tests.`);
    const failures = results.filter(r => !r.pass);
    if (failures.length === 0) {
      console.log(`ALL ${results.length} TESTS PASSED!`);
    } else {
      console.error(`${failures.length} TESTS FAILED:`, failures);
    }
  } else {
    console.error("global.SolluBill.runAllTests is not defined!");
  }
} catch (e) {
  console.error("Script failed during initialization:", e);
}
