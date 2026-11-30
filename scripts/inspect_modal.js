const fs = require('fs');
const html = fs.readFileSync('index.html', 'utf8');
const lines = html.split('\n');
lines.forEach((l, i) => {
  if (l.includes('universalStoreModal')) {
    console.log(`Line ${i}: ${l}`);
    for (let j = Math.max(0, i - 2); j <= Math.min(lines.length - 1, i + 35); j++) {
      console.log(`  ${j}: ${lines[j]}`);
    }
  }
});
