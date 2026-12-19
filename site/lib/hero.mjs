// Home hero: a cut orange whose slices are fields of work. You ask, the agent takes out one slice, and works like an expert.
// Inline SVG and CSS only. Each example is taken from the skill it names.
const C = { plum: '#D42A66', grape: '#7A4DFF', blue: '#0A66FF', kiwi: '#0B8577', mango: '#F5B400', lime: '#1B8A3D', violet: '#5B2FD6', sky: '#0B7FAB', ink: '#1C1C1F' };
const ICON = {
  web: '<rect x="-17" y="-13" width="34" height="26" rx="5"/><path d="M-17 -4H17"/>',
  business: '<path d="M-12 -16H6L12 -10V16H-12Z"/><path d="M-5 -3H5M-5 5H5"/>',
  video: '<rect x="-17" y="-13" width="34" height="26" rx="6"/><path d="M-4 -6L6 0L-4 6Z"/>',
  design: '<path d="M-14 14L-11 3L7 -15L15 -7L-3 11Z"/><path d="M2 -10L10 -2"/>',
  three: '<path d="M0 -17L15 -8V8L0 17L-15 8V-8Z"/><path d="M-15 -8L0 1L15 -8M0 1V17"/>',
  apps: '<rect x="-10" y="-17" width="20" height="34" rx="5"/><path d="M-2 11H2"/>',
  teach: '<path d="M0 -10C-6 -14 -12 -14 -17 -12V12C-12 10 -6 10 0 14C6 10 12 10 17 12V-12C12 -14 6 -14 0 -10ZM0 -10V14"/>',
  social: '<path d="M-16 -13H16V8H-2L-10 16V8H-16Z"/><path d="M-7 -3H7"/>',
};
// n marks the slice an example takes out. Angles run clockwise from the top.
const SLICES = [
  ['Design', 'design', C.plum, 0], ['3D', 'three', C.mango, 45, null, C.ink], ['Video', 'video', C.grape, 90, 2], ['Apps', 'apps', C.sky, 135],
  ['Teaching', 'teach', C.lime, 180], ['Business', 'business', C.kiwi, 225, 1], ['Websites', 'web', C.blue, 270, 0], ['Social', 'social', C.violet, 315],
];
const at = (r, deg) => { const a = (deg - 90) * Math.PI / 180; return [r * Math.cos(a), r * Math.sin(a)].map((v) => +v.toFixed(1)); };
const slice = ([name, icon, fill, deg, n, ink = '#fff']) => {
  const [a, b, c] = [at(48, deg), at(172, deg - 17.5), at(172, deg + 17.5)], [x, y] = at(126, deg), [dx, dy] = at(40, deg), nudge = deg === 225 ? -10 : deg === 135 ? 8 : 0;
  return `<g class="slice${n == null ? '' : ` pop n${n}`}" style="--dx:${dx}px;--dy:${dy}px">${n == null ? '' : `<path d="M${a}L${b}A172 172 0 0 1 ${c}Z" fill="#FFF3DF" stroke="#FFF3DF" stroke-width="34" stroke-linejoin="round"/>`}<path d="M${a}L${b}A172 172 0 0 1 ${c}Z" fill="${fill}" stroke="${fill}" stroke-width="20" stroke-linejoin="round"/><g transform="translate(${x + nudge / 2} ${y - (deg === 225 ? 19 : 14)})" fill="none" stroke="${ink}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round">${ICON[icon]}</g><text x="${x + nudge}" y="${y + (deg === 225 ? 20 : 25)}" text-anchor="middle" fill="${ink}">${name}</text></g>`;
};
const orange = () => `<svg class="orange" viewBox="-224 -262 448 480" role="img" aria-label="A cut orange. Each slice is a field: design, 3D, video, apps, teaching, business, websites and social." focusable="false">
<path d="M0 -206Q2 -232 -10 -250" fill="none" stroke="#7A3B1D" stroke-width="10" stroke-linecap="round"/><path d="M4 -212C16 -262 72 -272 102 -254C84 -212 42 -196 4 -212Z" fill="#22A34A"/><path d="M14 -215Q52 -230 86 -248" fill="none" stroke="#0F6B2C" stroke-width="5" stroke-linecap="round"/>
<circle r="212" fill="#F58A1F"/><circle r="197" fill="#FFF3DF"/>${[...SLICES].sort((p, q) => (p[4] != null) - (q[4] != null)).map(slice).join('')}<circle r="15" fill="#FFF3DF"/></svg>`;

const ASKS = [
  { ask: 'Make a website for my clinic.', skill: 'Business website', steps: [['Asks', 'Which pages do you need?'], ['Does', 'Builds it, with a contact form'], ['Checks', 'Fast, and easy to use']] },
  { ask: 'Write a quote for this job.', skill: 'Quotation builder', steps: [['Asks', 'How many revisions are included?'], ['Does', 'Prices every item you listed'], ['Checks', 'The totals add up']] },
  { ask: 'Turn this video into a Reel.', skill: 'Reels and Shorts', steps: [['Asks', 'Where will you post it?'], ['Does', 'Cuts it, with captions'], ['Checks', 'Text stays clear of the buttons']] },
];
const TICK = '<svg viewBox="0 0 20 20" aria-hidden="true" focusable="false"><path d="M4 10.500l4 4 8-9" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/></svg>';
const wires = (paths) => `<svg class="wires" viewBox="0 0 100 300" preserveAspectRatio="none" aria-hidden="true" focusable="false">${paths}</svg>`;
const wire = (d) => `<path class="wire" d="${d}"/>`;
const spark = (d, cls) => `<path class="spark ${cls}" pathLength="100" d="${d}"/>`;
const IN = [82, 150, 218].map((y) => `M0 ${y}C50 ${y} 50 150 100 150`), THROUGH = 'M0 150H100';

export const heroScene = () => `<div class="scene">
<div class="asks"><h2>You ask</h2><ul>${ASKS.map((a, i) => `<li class="n${i}">${a.ask}</li>`).join('')}</ul></div>
${wires(IN.map(wire).join('') + IN.map((d, i) => spark(d, `in n${i}`)).join(''))}
${orange()}
${wires(wire(THROUGH) + ASKS.map((_, i) => spark(THROUGH, `out n${i}`)).join(''))}
<div class="result"><h2>It works like an expert</h2><div class="stack">${ASKS.map((a, i) => `<div class="work n${i}"><h3>${a.skill}</h3><ul>${a.steps.map(([k, v]) => `<li><i>${TICK}</i><span><b>${k}</b>${v}</span></li>`).join('')}</ul></div>`).join('')}</div></div>
</div>`;
