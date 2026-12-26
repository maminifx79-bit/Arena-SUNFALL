import * as THREE from 'three';
import { GLTFLoader } from 'three/addons/loaders/GLTFLoader.js';

const fail = (error) => {
  window.SUNFALL_PROBE_ERROR = String(error?.stack || error);
  document.documentElement.dataset.probe = 'failed';
};

(async () => {
  try {
    const raw = atob(window.SUNFALL_EMBEDDED_GLB);
    const bytes = new Uint8Array(raw.length);
    for (let i = 0; i < raw.length; i++) bytes[i] = raw.charCodeAt(i);
    const glb = bytes.buffer;
    const loader = new GLTFLoader();
    const model = await new Promise((resolve, reject) => loader.parse(glb, '', resolve, reject));

    const scene = new THREE.Scene();
    scene.background = new THREE.Color('#272b35');
    scene.add(model.scene);
    scene.add(new THREE.HemisphereLight(0xb8c8e0, 0x29201b, 2.2));
    const key = new THREE.DirectionalLight(0xffd29b, 3.0);
    key.position.set(3, 5, 4);
    scene.add(key);

    const bounds = new THREE.Box3().setFromObject(model.scene);
    const center = bounds.getCenter(new THREE.Vector3());
    const size = bounds.getSize(new THREE.Vector3());
    const height = Math.max(size.y, 1);
    const camera = new THREE.PerspectiveCamera(38, 960 / 540, 0.01, height * 100);
    camera.position.set(center.x + height * 0.2, center.y + height * 0.22, center.z + height * 3.2);
    camera.lookAt(center);

    const canvas = document.querySelector('#game');
    const renderer = new THREE.WebGLRenderer({ canvas, antialias: true, alpha: false });
    renderer.setSize(960, 540, false);
    renderer.setPixelRatio(1);
    renderer.outputColorSpace = THREE.SRGBColorSpace;
    renderer.toneMapping = THREE.ACESFilmicToneMapping;
    renderer.toneMappingExposure = 1.1;

    const mixer = new THREE.AnimationMixer(model.scene);
    if (model.animations.length) mixer.clipAction(model.animations[0]).play();
    mixer.update(0.25);
    renderer.render(scene, camera);

    const skinned = [];
    model.scene.traverse((o) => { if (o.isSkinnedMesh) skinned.push(o); });
    const gl = renderer.getContext();
    const report = {
      status: 'PASS',
      title: document.title,
      webgl2: renderer.capabilities.isWebGL2 && gl instanceof WebGL2RenderingContext,
      renderer: gl.getParameter(gl.RENDERER),
      vendor: gl.getParameter(gl.VENDOR),
      embeddedGlbBytes: bytes.byteLength,
      meshes: model.scene.children.length,
      skinnedMeshes: skinned.length,
      skeletonBones: skinned.reduce((n, o) => n + o.skeleton.bones.length, 0),
      animationClips: model.animations.map((c) => ({ name: c.name, duration: c.duration })),
      mixerTime: mixer.time,
      drawCalls: renderer.info.render.calls,
      triangles: renderer.info.render.triangles,
      canvas: [canvas.width, canvas.height],
      bounds: { min: bounds.min.toArray(), max: bounds.max.toArray() },
    };
    if (!report.webgl2 || !report.skinnedMeshes || !report.skeletonBones || (window.SUNFALL_REQUIRE_ANIMATION && !report.animationClips.length) || !report.drawCalls) {
      throw new Error(`incomplete browser/render capability: ${JSON.stringify(report)}`);
    }
    window.SUNFALL_PROBE_REPORT = report;
    document.documentElement.dataset.probe = 'ready';
  } catch (error) {
    fail(error);
  }
})();
