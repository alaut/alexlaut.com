// Render every $$...$$ and $...$ in the given Markdown files with KaTeX, strict.
// Fails on anything rehype-katex would render as an error or silently drop
// (for example a bare \\ in display mode outside an environment).
// Usage: node scripts/check_math.mjs src/content/pages/g.md [...]
import fs from 'node:fs';
import katex from 'katex';

let bad = 0;
for (const file of process.argv.slice(2)) {
  let s = fs.readFileSync(file, 'utf8').replace(/^---[\s\S]*?\n---/, '');
  s = s.replace(/```[\s\S]*?```/g, ' ');
  const errors = [];
  let n = 0;
  const render = (tex, displayMode) => {
    n++;
    try {
      katex.renderToString(tex, { displayMode, throwOnError: true, strict: 'error' });
    } catch (e) {
      errors.push(`${displayMode ? 'display' : 'inline'} | ${tex.trim().replace(/\s+/g, ' ').slice(0, 90)} | ${e.message}`);
    }
  };
  s = s.replace(/\$\$([\s\S]+?)\$\$/g, (_, tex) => (render(tex, true), ' '));
  s.replace(/(?<![\\$])\$(?!\s)([^$\n]+?)(?<!\s)\$(?!\d)/g, (_, tex) => render(tex, false));
  bad += errors.length;
  console.log(`${file}: ${n} expressions, ${errors.length} errors`);
  for (const e of errors) console.log('  ' + e);
}
process.exit(bad ? 1 : 0);
