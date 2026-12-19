import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
import {readdirSync, readFileSync} from 'node:fs';
import {join, relative, sep} from 'node:path';

const name = 'remotion-best-practices';
const root = join('.agents', 'skills', name);
const lock = JSON.parse(readFileSync('skills-lock.json', 'utf8')).skills[name];
assert.equal(lock.source, 'remotion-dev/skills');
assert.match(lock.commit, /^[0-9a-f]{40}$/);

// Reproduce the skills CLI v2 lock digest offline for this copied skill.
const files = readdirSync(root, {recursive: true, withFileTypes: true})
  .filter((entry) => entry.isFile())
  .map((entry) => relative(root, join(entry.parentPath, entry.name)).split(sep).join('/'))
  .sort((a, b) => Buffer.compare(Buffer.from(a), Buffer.from(b)));
const hash = createHash('sha256');
for (const path of files) {
  const bytes = readFileSync(join(root, path));
  const data = bytes.includes(0) ? bytes : Buffer.from(bytes.toString().replaceAll('\r\n', '\n'));
  hash.update(`${path}\0${data.length}\0`).update(data);
}
assert.equal(hash.digest('hex'), lock.computedHash, 'Skill files differ from skills-lock.json');

const skill = readFileSync(join(root, 'SKILL.md'), 'utf8');
assert.match(skill, /^name: remotion-best-practices$/m);
const refs = new Set([...skill.matchAll(/\(\.\/(remotion-[a-z-]+\/REFERENCE\.md)\)/g)].map((m) => m[1]));
assert(refs.has('remotion-render/REFERENCE.md'));
for (const ref of refs) assert(files.includes(ref), `Missing ${ref}`);
console.log(`Remotion Agent Skills @ ${lock.commit.slice(0, 8)} OK (${files.length} files, ${refs.size} guides)`);

const studioSkills = ['art-direction', 'color-grading', 'korean-cinematography', 'motion-design',
  'quality-control', 'screenwriting', 'sound-design', 'visual-storytelling'];
for (const id of studioSkills) {
  const content = readFileSync(join('.agents', 'skills', id, 'SKILL.md'), 'utf8').replaceAll('\r\n', '\n');
  assert.ok(content.startsWith('---\nname: ' + id + '\ndescription: '), id);
  assert.match(content, /^description: .+\n---\n/m, id);
  assert.match(content, /^# .+/m, id);
  assert.equal((content.match(/^```/gm) || []).length % 2, 0, id);
}
console.log(studioSkills.length, 'local creative skills: metadata and Markdown OK');

const mathPath = join('.agents', 'skills', 'math-verification');
const math = readFileSync(join(mathPath, 'SKILL.md'), 'utf8').replaceAll('\r\n', '\n');
assert.match(math, /^---\nname: math-verification\ndescription: .+\n---\n/);
const guides = new Set([...math.matchAll(/\((references\/[a-z-]+\.md)\)/g)].map((m) => m[1]));
assert.ok(guides.size >= 9);
for (const ref of guides) {
  const guide = readFileSync(join(mathPath, ref), 'utf8');
  assert.match(guide, /^# .+/m, ref);
  assert.equal((guide.match(/^\x60{3}/gm) || []).length % 2, 0, ref);
}
console.log('math-verification: metadata and', guides.size, 'guides OK');

const groupSkills = ['school-tutor', 'security-review', 'task-routing'];
for (const id of groupSkills) {
  const content = readFileSync(join('.agents', 'skills', id, 'SKILL.md'), 'utf8').replaceAll('\r\n', '\n');
  assert.equal(content.split('\n')[1], 'name: ' + id);
  assert.match(content, /^---\nname: [a-z-]+\ndescription: [^:\n]+\n---\n\n# .+/);
}
console.log(groupSkills.length, 'group skills: metadata OK');
