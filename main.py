node = """import fs from 'fs';
let id = process.argv[2];
if (!id) {
  const f = fs.readdirSync('/input').find(x => x.endsWith('.in'));
  id = f.slice(0, -3);
}
const lines = fs.readFileSync(`/input/${id}.in`, 'utf8').split('\\n');
if (lines.length && lines[lines.length - 1] === '') lines.pop();
const [header, ...rows] = lines;
const seen = new Set();
const out = header === undefined ? [] : [header];
for (const row of rows) {
  if (!seen.has(row)) {
    seen.add(row);
    out.push(row);
  }
}
fs.mkdirSync('/output', { recursive: true });
fs.writeFileSync(`/output/${id}.out`, out.length ? out.join('\\n') + '\\n' : '');
"""

for target in ('/output/entry.txt', './entry.txt'):
    try:
        with open(target, 'w', encoding='utf-8') as f:
            f.write(node)
        break
    except OSError:
        continue
