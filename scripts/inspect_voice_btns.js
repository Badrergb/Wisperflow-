const fs = require('fs');
const html = fs.readFileSync('index.html', 'utf8');
const lines = html.split('\n');
lines.forEach((l, i) => {
  if (l.includes('sendBtn') || l.includes('Try Example') || l.includes('tryExBtn') || l.includes('Bill Order')) {
    console.log(`${i}: ${l.trim()}`);
  }
});
