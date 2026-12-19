import assert from 'node:assert/strict';
import {mkdirSync} from 'node:fs';
import {chromium} from 'playwright';
import {browserPath} from './browser.mjs';

mkdirSync('out',{recursive:true});
const browser = await chromium.launch({executablePath:browserPath});
try {
  const page = await browser.newPage({viewport:{width:640,height:360}});
  // Serve only local files in memory. No external assets or server required.
  const files = new Map([
    ['/gsap.js','node_modules/gsap/dist/gsap.min.js'],
    ['/three.module.js','node_modules/three/build/three.module.js'],
    ['/three.core.js','node_modules/three/build/three.core.js'],
  ]);
  await page.route('**/*', route => {
    const url = new URL(route.request().url());
    if (url.host !== 'liz-al.test') return route.abort();
    if (url.pathname === '/') return route.fulfill({contentType:'text/html',
      body:'<body style="margin:0"><script src="/gsap.js"></script></body>'});
    const path = files.get(url.pathname);
    return path ? route.fulfill({path,contentType:'text/javascript'}) : route.abort();
  });
  await page.goto('https://liz-al.test/');
  const result = await page.evaluate(async () => {
    const THREE = await import('/three.module.js');
    const renderer = new THREE.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});
    renderer.setSize(640,360);
    document.body.append(renderer.domElement);
    const camera = new THREE.PerspectiveCamera(45,640/360,0.1,30);
    camera.position.z = 5;
    const scene = new THREE.Scene();
    scene.background = new THREE.Color('#08091a');
    const mesh = new THREE.Mesh(new THREE.TorusKnotGeometry(1,0.28,180,24), new THREE.MeshNormalMaterial());
    scene.add(mesh);
    renderer.render(scene,camera);
    const before = renderer.domElement.toDataURL();
    gsap.to(mesh.rotation,{paused:true,duration:1,x:1.6,ease:'none'}).seek(0.5);
    renderer.render(scene,camera);
    const gl = renderer.getContext();
    return {three:THREE.REVISION, gsap:gsap.version, angle:mesh.rotation.x,
      changed:before !== renderer.domElement.toDataURL(), triangles:renderer.info.render.triangles,
      error:gl.getError(), version:gl.getParameter(gl.VERSION)};
  });
  assert.equal(result.error,0);
  assert.equal(result.angle,0.8);
  assert.ok(result.changed && result.triangles>0);
  await page.screenshot({path:'out/webgl.png'});
  console.log('Playwright / Chromium',browser.version(),result);
} finally {
  await browser.close();
}
