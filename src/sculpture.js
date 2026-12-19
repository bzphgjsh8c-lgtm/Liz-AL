import {Euler, Vector3, Color} from 'three';
import {gsap} from 'gsap';

const tau = 2 * Math.PI;
const ease = gsap.parseEase('sine.inOut');

// All geometry is sampled from the playhead. Any frame can render first.
export function draw(ctx, progress, colors) {
  const phase = progress * tau;
  const beat = progress * colors.length;
  const index = Math.floor(beat);
  const accent = new Color(colors[index]);
  const next = new Color(colors[(index + 1) % colors.length]);
  const blend = ease(beat - index);
  const tilt = new Euler(0.55 * Math.sin(phase + 0.4), 0.45 * Math.cos(phase), phase - 0.5);
  const contours = [];
  const count = 196;
  for (let i = 0; i < count; i++) {
    const u = i / count * tau;
    const wave = Math.sin(3 * u - 2 * phase);
    const r = 287 + 67 * wave;
    const center = new Vector3(r * Math.cos(u), r * Math.sin(u), 160 * Math.cos(3 * u - 2 * phase));
    const radius = 116 + 34 * Math.cos(5 * u + phase) + 18 * Math.sin(phase * 4);
    const twist = Math.sin(u * 3 - phase) * 0.85;
    const a = new Vector3(Math.cos(u), Math.sin(u), 0).multiplyScalar(radius);
    const b = new Vector3(-Math.sin(u)*Math.sin(twist), Math.cos(u)*Math.sin(twist), Math.cos(twist))
      .multiplyScalar(radius * 1.28);
    for (const v of [center, a, b]) v.applyEuler(tilt);
    const hue = 0.5 + 0.5 * Math.sin(2 * u + phase);
    const color = accent.clone().lerp(next, blend).lerp(new Color('#6354ff'), hue * 0.88);
    contours.push({center, a, b, color, u});
  }

  ctx.clearRect(0, 0, 1120, 1080);
  ctx.save();
  ctx.translate(560, 540);
  ctx.scale(0.88, 0.88);
  const light = ctx.createRadialGradient(0, 0, 20, 0, 0, 510);
  light.addColorStop(0, '#' + accent.clone().lerp(next, blend).getHexString() + '28');
  light.addColorStop(1, '#100c3000');
  ctx.fillStyle = light;
  ctx.fillRect(-560,-540,1120,1080);
  // Painter's order, using two projected basis vectors per circle.
  contours.sort((a,b) => a.center.z - b.center.z);
  for (const {center, a, b, color, u} of contours) {
    const depth = (center.z + 400) / 800;
    const curve = new Path2D();
    curve.arc(0, 0, 1, 0, tau);
    const path = new Path2D();
    path.addPath(curve, new DOMMatrix([a.x,a.y,b.x,b.y,center.x,center.y]));
    ctx.fillStyle = 'rgba(7,9,28,0.105)';
    ctx.fill(path);
    const shine = Math.pow(Math.max(0, Math.cos(3*u + phase*2)), 10);
    ctx.strokeStyle = '#' + color.multiplyScalar(0.28 + depth * 1.15)
      .lerp(new Color('#ffffff'), shine * 0.53).getHexString();
    ctx.lineWidth = 1.55 + depth * 1.5;
    ctx.stroke(path);
  }
  ctx.restore();
}
