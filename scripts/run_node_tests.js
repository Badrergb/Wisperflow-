const fs = require('fs');

const html = fs.readFileSync('index.html', 'utf8');

// Global mocks
global.window = global;
global.document = {
  getElementById: (id) => null,
  querySelector: () => null,
  querySelectorAll: () => [],
  addEventListener: () => {},
  createElement: () => ({ setAttribute: () => {}, appendChild: () => {}, style: {} })
};
global.localStorage = {
  getItem: () => null,
  setItem: () => {},
  removeItem: () => {}
};
global.navigator = { userAgent: 'node' };

// Extract JavaScript from index.html
const scriptMatch = html.match(/<script>([\s\S]*?)<\/script>/);
if (!scriptMatch) {
  console.error("No <script> found");
  process.exit(1);
}

try {
  eval(scriptMatch[1]);
  console.log("Script evaluated successfully.");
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
    console.error("global.SolluBill.runAllTests not found!");
  }
} catch (e) {
  console.error("Evaluation error:", e);
}
