// Three.js 3B görüntüleyici — OrbitCAD sahnesi, katmanlar, kamera modları, seçim ve dışa aktarım
import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { GLTFExporter } from 'three/addons/exporters/GLTFExporter.js';
import { norm, normalize, cross } from './constants.js';
import { interpolateStateAt } from './simulate.js';

/** Fizik (z-up) → Three.js (Y-up, sağ el): (x,y,z)_phys -> (x, z, -y)_three */
export function toThree(v) { return new THREE.Vector3(v[0], v[2], -v[1]); }
/** Three.js → fizik: (X,Y,Z) -> (X, -Z, Y) */
export function fromThree(v) { return [v.x, -v.z, v.y]; }

export class Viewer3D {
  constructor(container) {
    this.container = container;
    this.cameraMode = 'auto';
    this.layers = { planet: true, orbit: true, trail: true, velocity: true, soi: false, apsides: true, groundTrack: true, stars: true };
    this.result = null;
    this.planet = null;
    this.samplesScene = []; // THREE.Vector3, planet radius = 1 birim
    this.ballPos = new THREE.Vector3(1.2, 0, 0);
    this.orbitMaxR = 1.2;
    this.dragMode = false;
    this._lastFollowBall = new THREE.Vector3();
    this._groundTrackPoints = null;
    this.spinAngle = 0; // gezegenin görsel dönüş açısı [rad] (fizik +z ekseni = Three.js +Y)
    this._planetTexCache = new Map();
    // görüntülenen zaman penceresi (tur aralığı); varsayılan: tüm simülasyon
    this.viewT0 = 0; this.viewT1 = Infinity; this.viewIsFull = true;
    this.viewIndexStart = 0; this.viewIndexEnd = 0;

    const renderer = new THREE.WebGLRenderer({ antialias: true, alpha: false, preserveDrawingBuffer: true, logarithmicDepthBuffer: true });
    renderer.setPixelRatio(Math.min(window.devicePixelRatio || 1, 2));
    renderer.setSize(container.clientWidth || 800, container.clientHeight || 600);
    renderer.setClearColor(0x050912, 1);
    renderer.outputColorSpace = THREE.SRGBColorSpace;
    container.appendChild(renderer.domElement);
    this.renderer = renderer;

    const scene = new THREE.Scene();
    scene.fog = null;
    this.scene = scene;
    const camera = new THREE.PerspectiveCamera(45, (container.clientWidth || 800) / (container.clientHeight || 600), 0.01, 1e8);
    camera.position.set(3.4, 2.2, 4.8);
    this.camera = camera;

    const controls = new OrbitControls(camera, renderer.domElement);
    controls.enableDamping = true;
    controls.dampingFactor = 0.08;
    controls.minDistance = 0.08;
    controls.maxDistance = 1e7;
    controls.zoomSpeed = 0.9;
    controls.rotateSpeed = 0.75;
    controls.panSpeed = 0.8;
    controls.target.set(0, 0, 0);
    this.controls = controls;

    // Işıklar
    scene.add(new THREE.HemisphereLight(0xcfe6ff, 0x0a1120, 1.15));
    const sun = new THREE.DirectionalLight(0xffffff, 2.6);
    sun.position.set(5, 4, 6);
    scene.add(sun);
    const rim = new THREE.DirectionalLight(0x4fd1ff, 0.65);
    rim.position.set(-6, -2, -4);
    scene.add(rim);

    // Gruplar
    this.starsGroup = new THREE.Group();
    this.planetGroup = new THREE.Group();
    this.orbitGroup = new THREE.Group();
    this.trailGroup = new THREE.Group();
    this.markersGroup = new THREE.Group();
    this.apsidesGroup = new THREE.Group();
    this.soiGroup = new THREE.Group();
    this.groundTrackGroup = new THREE.Group();
    this.vectorGroup = new THREE.Group();
    this.launchGroup = new THREE.Group();
    scene.add(this.starsGroup, this.planetGroup, this.orbitGroup, this.trailGroup, this.markersGroup, this.apsidesGroup, this.soiGroup, this.groundTrackGroup, this.vectorGroup, this.launchGroup);

    this._buildStars();
    this._buildPlanetDefault();
    this._buildBall();

    this.raycaster = new THREE.Raycaster();
    this.pointer = new THREE.Vector2();

    this._resizeObserver = new ResizeObserver(() => this.resize());
    this._resizeObserver.observe(container);
    this.resize();
  }

  _buildStars() {
    const count = 2400, pos = new Float32Array(count * 3);
    // deterministik rastgele
    let seed = 1234567;
    const rnd = () => { seed = (seed * 1664525 + 1013904223) >>> 0; return seed / 4294967296; };
    for (let i = 0; i < count; i++) {
      const u = rnd() * 2 - 1, th = rnd() * Math.PI * 2, r = 5e5;
      const s = Math.sqrt(1 - u * u);
      pos[i * 3] = r * s * Math.cos(th); pos[i * 3 + 1] = r * u; pos[i * 3 + 2] = r * s * Math.sin(th);
    }
    const geo = new THREE.BufferGeometry();
    geo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
    const mat = new THREE.PointsMaterial({ color: 0xcfe4ff, size: 1.4, sizeAttenuation: false, transparent: true, opacity: 0.85, depthWrite: false });
    const pts = new THREE.Points(geo, mat);
    this.starsGroup.add(pts);
  }

  _buildPlanetDefault() {
    this.planetMesh = new THREE.Mesh(new THREE.SphereGeometry(1, 96, 64), new THREE.MeshStandardMaterial({ color: 0x2f6fb3, roughness: 0.8, metalness: 0.04, emissive: 0x08182c, emissiveIntensity: 0.5 }));
    this.planetMesh.name = 'Planet';
    this.planetWire = new THREE.Mesh(new THREE.SphereGeometry(1.003, 36, 24), new THREE.MeshBasicMaterial({ color: 0x8fd4ff, wireframe: true, transparent: true, opacity: 0.055, depthWrite: false }));
    this.planetWire.name = 'PlanetGrid';
    this.planetGroup.add(this.planetMesh, this.planetWire);
    // ekvator çemberi ve dönme ekseni
    const eqPts = [];
    for (let i = 0; i <= 180; i++) { const a = (i / 180) * Math.PI * 2; eqPts.push(new THREE.Vector3(Math.cos(a), 0, Math.sin(a))); }
    this.equatorLine = new THREE.Line(new THREE.BufferGeometry().setFromPoints(eqPts), new THREE.LineBasicMaterial({ color: 0xffd166, transparent: true, opacity: 0.55 }));
    this.planetGroup.add(this.equatorLine);
    this.axisLine = new THREE.Line(new THREE.BufferGeometry().setFromPoints([new THREE.Vector3(0, -1.35, 0), new THREE.Vector3(0, 1.35, 0)]), new THREE.LineDashedMaterial({ color: 0x7fb7e6, dashSize: 0.06, gapSize: 0.04, transparent: true, opacity: 0.5 }));
    this.axisLine.computeLineDistances();
    this.planetGroup.add(this.axisLine);
  }

  _buildBall() {
    this.ball = new THREE.Mesh(new THREE.SphereGeometry(1, 24, 16), new THREE.MeshStandardMaterial({ color: 0xffd166, emissive: 0xff8a4c, emissiveIntensity: 1.15, roughness: 0.35, metalness: 0.2 }));
    this.ball.name = 'Ball';
    this.scene.add(this.ball);
    this.ballGlow = new THREE.Sprite(new THREE.SpriteMaterial({ map: this._glowTexture(), color: 0xffb347, transparent: true, opacity: 0.7, depthWrite: false, blending: THREE.AdditiveBlending }));
    this.ball.add(this.ballGlow);
  }
  _glowTexture() {
    const c = document.createElement('canvas'); c.width = c.height = 64;
    const ctx = c.getContext('2d');
    const g = ctx.createRadialGradient(32, 32, 2, 32, 32, 32);
    g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(0.35, 'rgba(255,210,120,0.6)'); g.addColorStop(1, 'rgba(255,160,60,0)');
    ctx.fillStyle = g; ctx.fillRect(0, 0, 64, 64);
    const tex = new THREE.CanvasTexture(c); tex.colorSpace = THREE.SRGBColorSpace; return tex;
  }

  // --- prosedürel gezegen yüzeyi (CanvasTexture 1024×512, eşdikdörtgen) ---
  // Dönüşün görselde belli olması için kıtalar / kraterler / bantlar / çatlaklar çizilir;
  // doku gövde çerçevesine sabittir ve gezegenle birlikte döner.
  _planetKind(planet) {
    const n = (planet.name || '').toLocaleLowerCase('tr').trim();
    if (n.includes('dünya') || n.includes('dunya') || n.includes('earth')) return 'earth';
    if (n === 'ay' || n.includes('moon')) return 'moon';
    if (n.includes('mars')) return 'mars';
    if (n.includes('merkür') || n.includes('merkur') || n.includes('mercury')) return 'mercury';
    if (n.includes('venüs') || n.includes('venus')) return 'venus';
    if (n.includes('jüpiter') || n.includes('jupiter')) return 'jupiter';
    if (n.includes('satürn') || n.includes('saturn')) return 'saturn';
    if (n.includes('uranüs') || n.includes('uranus')) return 'uranus';
    if (n.includes('neptün') || n.includes('neptune')) return 'neptune';
    if (n.includes('plüton') || n.includes('pluto')) return 'pluto';
    if (n.includes('titan')) return 'titan';
    if (n.includes('europa') || n.includes('enceladus') || n.includes('mimas')) return 'ice';
    if (n.includes('buz')) return 'ice';
    if (n.includes('demir')) return 'iron';
    if (n.includes('kaya') || n.includes('gezengenek')) return 'rock';
    if (n.includes('seres') || n.includes('ceres') || n.includes('vesta')) return 'rock';
    return 'earth';
  }

  _planetTexture(kind) {
    if (this._planetTexCache.has(kind)) return this._planetTexCache.get(kind);
    const W = 1024, H = 512; // çizim koordinatları; tuval 2× çözünürlükte (2048×1024)
    const cv = document.createElement('canvas'); cv.width = W * 2; cv.height = H * 2;
    const g = cv.getContext('2d');
    g.scale(2, 2);
    // deterministik PRNG (tür başına sabit tohum)
    let seed = ([0, 11, 23, 37, 41, 53, 67, 71, 83, 97, 101, 113, 127, 131, 149].reduce((a, b) => a + b, 0) + kind.length * 977 + kind.charCodeAt(0) * 31) >>> 0;
    const rnd = () => { seed = (seed * 1664525 + 1013904223) >>> 0; return seed / 4294967296; };
    const R = (a, b) => a + (b - a) * rnd();
    const pick = (arr) => arr[Math.floor(rnd() * arr.length)];
    const fillGrad = (stops) => {
      const gr = g.createLinearGradient(0, 0, 0, H);
      for (const [t, c] of stops) gr.addColorStop(t, c);
      g.fillStyle = gr; g.fillRect(0, 0, W, H);
    };
    const blob = (x, y, rx, ry, color, alpha = 1) => {
      g.save(); g.globalAlpha = alpha; g.fillStyle = color;
      g.beginPath(); g.ellipse(x, y, rx, ry, 0, 0, Math.PI * 2); g.fill(); g.restore();
    };
    const noiseBlobs = (count, colors, rMin, rMax, alpha) => {
      for (let i = 0; i < count; i++) blob(R(0, W), R(0, H), R(rMin, rMax), R(rMin, rMax) * R(0.5, 0.95), pick(colors), alpha * R(0.45, 1));
    };
    const caps = (color, hMin, hMax) => {
      for (let x = -24; x < W + 24; x += 22) {
        blob(x + R(0, 22), 0, R(18, 32), R(hMin, hMax), color, 0.96);
        blob(x + R(0, 22), H, R(18, 32), R(hMin, hMax), color, 0.96);
      }
    };
    const craters = (count, dark, light, rMin = 2, rMax = 12) => {
      for (let k = 0; k < count; k++) {
        const x = R(0, W), y = R(0, H), r = R(rMin, rMax);
        blob(x, y, r, r * R(0.85, 1), dark, 0.34);
        blob(x + r * 0.12, y + r * 0.12, r * 0.7, r * 0.65, light, 0.25);
        g.save(); g.globalAlpha = 0.42; g.strokeStyle = light; g.lineWidth = Math.max(0.8, r * 0.15);
        g.beginPath(); g.arc(x, y, r, 0.1 * Math.PI, 0.9 * Math.PI); g.stroke(); g.restore();
      }
    };
    const graticule = (alpha = 0.06, eqAlpha = 0.14) => {
      g.save(); g.lineWidth = 1; g.strokeStyle = `rgba(255,255,255,${alpha})`;
      for (let i = 1; i < 12; i++) { g.beginPath(); g.moveTo(W * i / 12, 0); g.lineTo(W * i / 12, H); g.stroke(); }
      for (let j = 1; j < 8; j++) { g.beginPath(); g.moveTo(0, H * j / 8); g.lineTo(W, H * j / 8); g.stroke(); }
      g.strokeStyle = `rgba(255,255,255,${eqAlpha})`; g.beginPath(); g.moveTo(0, H / 2); g.lineTo(W, H / 2); g.stroke();
      g.restore();
    };
    const gasGiant = (bands, spot, bandMin = 10, bandMax = 34) => {
      let y = 0;
      while (y < H) {
        const h = R(bandMin, bandMax);
        g.fillStyle = pick(bands); g.fillRect(0, y - 1, W, h + 2);
        for (let k = 0; k < 6; k++) blob(R(0, W), y + h / 2 + R(-4, 4), R(40, 130), R(2, 6), pick(bands), 0.35);
        y += h;
      }
      const dark = g.createLinearGradient(0, 0, 0, H);
      dark.addColorStop(0, 'rgba(0,0,0,0.34)'); dark.addColorStop(0.14, 'rgba(0,0,0,0)');
      dark.addColorStop(0.86, 'rgba(0,0,0,0)'); dark.addColorStop(1, 'rgba(0,0,0,0.34)');
      g.fillStyle = dark; g.fillRect(0, 0, W, H);
      if (spot) {
        blob(spot.x, spot.y, spot.rx, spot.ry, spot.color, 0.88);
        blob(spot.x, spot.y, spot.rx * 0.62, spot.ry * 0.6, spot.color2 || spot.color, 0.75);
      }
      graticule(0.04, 0.09);
    };

    if (kind === 'earth') {
      fillGrad([[0, '#0a2140'], [0.5, '#134273'], [1, '#0a2140']]);
      const land = ['#2f7d4f', '#3a8b57', '#4f8f4e', '#6f8f4a', '#8a7c4d'];
      for (let k = 0; k < 9; k++) {
        let px = R(40, W - 40), py = R(85, H - 85);
        const col = pick(land), nB = Math.floor(R(8, 15));
        for (let b = 0; b < nB; b++) {
          const rx = R(24, 78), ry = R(14, 48);
          blob(px, py, rx, ry, col, 0.96);
          blob(px - rx * 0.2, py - ry * 0.25, rx * 0.5, ry * 0.45, '#7da85c', 0.32);
          px += R(-68, 68); py += R(-42, 42);
        }
      }
      for (let k = 0; k < 28; k++) blob(R(0, W), R(36, H - 36), R(28, 90), R(3.5, 9), '#ffffff', 0.085);
      caps('#eef6ff', 14, 34);
      graticule(0.055, 0.15);
    } else if (kind === 'mars') {
      fillGrad([[0, '#78381f'], [0.5, '#b65a3a'], [1, '#78381f']]);
      noiseBlobs(42, ['#8f4529', '#c76d47', '#6e311d', '#d98c63'], 28, 105, 0.32);
      craters(55, '#5e2c1a', '#d58a63', 2, 10);
      caps('#f3e6dc', 8, 15);
      graticule(0.045, 0.11);
    } else if (kind === 'moon' || kind === 'mercury') {
      const base = kind === 'moon' ? ['#666c77', '#8e95a1', '#666c77'] : ['#5f5a54', '#89837b', '#5f5a54'];
      fillGrad([[0, base[0]], [0.5, base[1]], [1, base[2]]]);
      noiseBlobs(34, kind === 'moon' ? ['#565c67', '#9aa2ae', '#787f8b'] : ['#524d47', '#97918a', '#736d66'], 36, 120, 0.38);
      craters(90, '#3f434b', '#c2c8d2', 2, 12);
      graticule(0.045, 0.1);
    } else if (kind === 'venus') {
      fillGrad([[0, '#8a6a3c'], [0.5, '#d3b072'], [1, '#8a6a3c']]);
      for (let k = 0; k < 46; k++) {
        const col = pick(['#e6cc95', '#b8935a', '#f0dcae', '#a17f4b']);
        g.save(); g.globalAlpha = 0.24; g.strokeStyle = col; g.lineWidth = R(4, 14); g.lineCap = 'round';
        const y = R(20, H - 20), x = R(-60, W - 120), len = R(160, 420);
        g.beginPath(); g.moveTo(x, y); g.bezierCurveTo(x + len * 0.33, y + R(-26, 26), x + len * 0.66, y + R(-26, 26), x + len, y + R(-14, 14)); g.stroke();
        g.restore();
      }
      graticule(0.04, 0.1);
    } else if (kind === 'jupiter') {
      gasGiant(['#c9a37a', '#b58a60', '#e3cba6', '#8f6746', '#d8b78e', '#a67a55', '#f0e0c4', '#6f4f36'], { x: W * 0.62, y: H * 0.63, rx: 50, ry: 23, color: '#c1543a', color2: '#e07a55' }, 12, 38);
    } else if (kind === 'saturn') {
      gasGiant(['#d9c08a', '#c2a670', '#ead7a8', '#b89a62', '#f0e3c0', '#cdb27c'], null, 12, 34);
    } else if (kind === 'uranus') {
      gasGiant(['#9fd8e0', '#aee2e8', '#8fcbd4', '#b9e9ee', '#97d2da'], null, 16, 44);
    } else if (kind === 'neptune') {
      gasGiant(['#2f5fbf', '#3a6fd0', '#2a52a8', '#4a7fe0', '#244a9a'], { x: W * 0.3, y: H * 0.6, rx: 38, ry: 17, color: '#142c66', color2: '#1d3b80' }, 14, 40);
    } else if (kind === 'ice') {
      fillGrad([[0, '#9fbfd4'], [0.5, '#e6f2f8'], [1, '#9fbfd4']]);
      noiseBlobs(26, ['#f4fafd', '#c3dbe8', '#d7e9f2'], 40, 130, 0.45);
      for (let k = 0; k < 34; k++) {
        g.save(); g.globalAlpha = R(0.25, 0.55); g.strokeStyle = pick(['#a8613f', '#8a4d33', '#7f9bb5', '#b57a55']); g.lineWidth = R(1, 2.6); g.lineCap = 'round';
        let x = R(0, W), y = R(30, H - 30);
        g.beginPath(); g.moveTo(x, y);
        const segs = Math.floor(R(3, 6));
        for (let s = 0; s < segs; s++) { x += R(30, 110); y += R(-34, 34); g.lineTo(x, y); }
        g.stroke(); g.restore();
      }
      graticule(0.05, 0.12);
    } else if (kind === 'titan') {
      fillGrad([[0, '#8f5a1f'], [0.5, '#d5923c'], [1, '#8f5a1f']]);
      noiseBlobs(30, ['#e0a04a', '#b97a2e', '#f0b968', '#96622a'], 36, 130, 0.28);
      graticule(0.04, 0.1);
    } else if (kind === 'iron') {
      fillGrad([[0, '#565e68'], [0.5, '#98a1ab'], [1, '#565e68']]);
      noiseBlobs(36, ['#6e7681', '#b6bec7', '#4d545e'], 24, 110, 0.3);
      graticule(0.06, 0.16);
    } else { // rock / pluto
      const pal = kind === 'pluto' ? ['#6b503c', '#b08a68', '#6b503c'] : ['#4f5a66', '#8a95a1', '#4f5a66'];
      fillGrad([[0, pal[0]], [0.5, pal[1]], [1, pal[2]]]);
      noiseBlobs(40, kind === 'pluto' ? ['#d8c1a2', '#8a6a52', '#5a4232'] : ['#6b7785', '#a4aeb9', '#5d6873'], 30, 110, 0.34);
      craters(50, '#353d47', '#c4ccd6', 2, 11);
      graticule(0.05, 0.12);
    }

    const tex = new THREE.CanvasTexture(cv);
    tex.colorSpace = THREE.SRGBColorSpace;
    tex.wrapS = THREE.RepeatWrapping;
    tex.anisotropy = Math.min(8, (this.renderer.capabilities && this.renderer.capabilities.getMaxAnisotropy && this.renderer.capabilities.getMaxAnisotropy()) || 1);
    this._planetTexCache.set(kind, tex);
    return tex;
  }

  _applyPlanetSurface(planet) {
    const kind = this._planetKind(planet);
    const tex = this._planetTexture(kind);
    const m = this.planetMesh.material;
    m.map = tex; m.emissiveMap = tex;
    m.color.setHex(0xffffff); m.emissive.setHex(0xffffff); m.emissiveIntensity = 0.15;
    m.roughness = kind === 'iron' ? 0.45 : 0.82;
    m.metalness = kind === 'iron' ? 0.35 : 0.03;
    m.needsUpdate = true;
    this.planetKind = kind;
  }

  resize() {
    const w = this.container.clientWidth || 1, h = this.container.clientHeight || 1;
    this.renderer.setSize(w, h, false);
    this.camera.aspect = w / h;
    this.camera.updateProjectionMatrix();
  }

  /**
   * Yeni simülasyon sonucunu sahneye yükle.
   * view: { t0, t1, full, elsStart } — görüntülenecek zaman penceresi (tur aralığı).
   * Tüm simülasyon `result` içinde durur; görüntüleyici yalnızca [t0, t1] penceresini çizer.
   */
  setResult(result, planet, view = null) {
    this.result = result;
    this.planet = planet;
    const R = planet.radius;
    const samples = result.samples;
    const n = samples.t.length;
    const ts = samples.t, totalT = ts[n - 1];
    const vt0 = view && Number.isFinite(view.t0) ? Math.max(ts[0], Math.min(totalT, view.t0)) : ts[0];
    const vt1 = view && Number.isFinite(view.t1) ? Math.max(vt0, Math.min(totalT, view.t1)) : totalT;
    this.viewT0 = vt0; this.viewT1 = vt1;
    this.viewIsFull = !view || !!view.full || (vt0 <= ts[0] + 1e-12 && vt1 >= totalT - 1e-12);
    const epsT = Math.max(1e-12, (totalT - ts[0]) * 1e-12);
    let i0 = 0; while (i0 + 1 < n && ts[i0 + 1] <= vt0 + epsT) i0++;
    let i1 = n - 1; while (i1 > 0 && ts[i1 - 1] >= vt1 - epsT) i1--;
    if (i1 < i0) i1 = i0;
    this.viewIndexStart = i0; this.viewIndexEnd = i1;
    this.orbitMaxR = 1;
    this.samplesScene = [];
    for (let i = 0; i < n; i++) {
      const q = samples.r[i];
      this.samplesScene.push(new THREE.Vector3(q[0] / R, q[2] / R, -q[1] / R));
    }
    this._lastFollowBall.copy(this.samplesScene[i0]);

    // --- gezegen ölçeği
    this.planetMesh.scale.set(planet.equatorialRadius / R, planet.polarRadius / R, planet.equatorialRadius / R);
    this.planetWire.scale.copy(this.planetMesh.scale);
    this.equatorLine.scale.set(planet.equatorialRadius / R, 1, planet.equatorialRadius / R);
    // yüzey dokusu (gezegen türüne göre prosedürel; dönüşte görünür)
    this._applyPlanetSurface(planet);
    // görsel dönüş açısını sıfırla (t = 0)
    this.spinAngle = 0;
    this.planetGroup.rotation.y = 0;
    this.launchGroup.rotation.y = 0;
    this.groundTrackGroup.rotation.y = 0;
    this.ballVisualRadius = 0.042;

    // --- tam yörünge tüpü
    this._rebuildOrbitTube(result, planet);
    // --- uçulan iz (line, drawRange ile güncellenir)
    const pos = new Float32Array(n * 3);
    for (let i = 0; i < n; i++) { const p = this.samplesScene[i]; pos[i * 3] = p.x; pos[i * 3 + 1] = p.y; pos[i * 3 + 2] = p.z; }
    const trailGeo = new THREE.BufferGeometry();
    trailGeo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
    trailGeo.setDrawRange(i0, 1); // iz yalnızca pencerenin başından itibaren çizilir
    this.trailLine = new THREE.Line(trailGeo, new THREE.LineBasicMaterial({ color: 0x51d6ff, transparent: true, opacity: 0.95 }));
    this.trailGroup.clear(); this.trailGroup.add(this.trailLine);

    // --- apsis işaretleri (tur aralığı seçiliyse pencerenin başındaki osculating elemanlar)
    this.apsidesGroup.clear();
    const el = (view && view.elsStart) || result.initial_elements;
    const addMarker = (group, posPhys, color, radius = 0.032) => {
      if (!posPhys) return;
      const m = new THREE.Mesh(new THREE.SphereGeometry(radius, 16, 12), new THREE.MeshBasicMaterial({ color }));
      m.position.copy(toThree(posPhys).divideScalar(R));
      group.add(m);
      return m;
    };
    if (el.rpVec) addMarker(this.apsidesGroup, el.rpVec, 0x4fd1ff, 0.034);
    if (el.raVec && el.conic === 'elliptic' && el.e > 1e-9) addMarker(this.apsidesGroup, el.raVec, 0xa78bfa, 0.034);
    // başlangıç halkası (yüzeyde, küçük)
    this.launchPad = new THREE.Mesh(new THREE.TorusGeometry(0.075, 0.014, 8, 40), new THREE.MeshBasicMaterial({ color: 0x45d483 }));
    const dirPad = this.samplesScene[0].clone().normalize();
    const physDirPad = [dirPad.x, -dirPad.z, dirPad.y];
    const rsPad = planet.surfaceRadiusDir(physDirPad) / R;
    this.launchPad.position.copy(dirPad.multiplyScalar(rsPad * 1.012));
    this.launchPad.lookAt(this.launchPad.position.clone().multiplyScalar(2));
    this.launchGroup.clear(); this.launchGroup.add(this.launchPad);

    // --- olay işaretleri
    this.markersGroup.clear();
    const evEps = Math.max(1e-9, totalT * 1e-9);
    const addEventMarker = (te, color) => {
      if (te === null || te === undefined) return;
      if (te < vt0 - evEps || te > vt1 + evEps) return; // pencere dışındaki olaylar çizilmez
      let i = 0, best = Infinity;
      for (let k = 0; k < n; k++) { const d = Math.abs(samples.t[k] - te); if (d < best) { best = d; i = k; } }
      const m = new THREE.Mesh(new THREE.OctahedronGeometry(0.045, 0), new THREE.MeshBasicMaterial({ color }));
      m.position.copy(this.samplesScene[i]).multiplyScalar(1.002);
      this.markersGroup.add(m);
    };
    addEventMarker(result.events.impact_time_s, 0xf87171);
    addEventMarker(result.events.soi_crossing_time_s, 0xa78bfa);
    addEventMarker(result.events.stop_radius_time_s, 0xf5c451);
    addEventMarker(result.events.energy_zero_time_s, result.events.energy_zero_time_s === 0 ? 0x45d483 : 0x45d483);

    // --- SOI küresi
    this.soiGroup.clear();
    const soi = result.config_summary.soi_radius_m;
    if (soi && soi > 0) {
      const sr = soi / R;
      const sm = new THREE.Mesh(new THREE.SphereGeometry(sr, 28, 18), new THREE.MeshBasicMaterial({ color: 0xa78bfa, wireframe: true, transparent: true, opacity: 0.2, depthWrite: false }));
      this.soiGroup.add(sm);
    }

    // --- yer izi (dönen gezegen)
    this._rebuildGroundTrack(result, planet);

    // --- hız vektörü oku
    this.vectorGroup.clear();
    this.velocityArrow = new THREE.ArrowHelper(new THREE.Vector3(1, 0, 0), new THREE.Vector3(), 0.5, 0x51d6ff, 0.11, 0.06);
    this.vectorGroup.add(this.velocityArrow);

    // --- başlangıç topu konumu (pencerenin başı) / kamera
    this.ball.position.copy(this.samplesScene[i0]);
    this.ball.scale.setScalar(this.ballVisualRadius * Math.max(1, Math.min(1.8, this.orbitMaxR * 0.35)));
    this.ballGlow.scale.setScalar(4.2);
    this.setLayers(this.layers);
    this.fitView(true);
    this._applyCameraMode(true);
  }

  _rebuildOrbitTube(result, planet) {
    this.orbitGroup.clear();
    const R = planet.radius;
    const samples = result.samples;
    const n = samples.t.length;
    const el = result.initial_elements;
    const ts = samples.t, totalT = ts[n - 1];
    const t0 = this.viewT0, t1 = this.viewT1;
    const period = el.period;
    const singleLoop = !(period !== null && period > 0 && totalT > period * 1.002);
    // Görüntülenen pencere [t0, t1] (tüm turlar ya da seçili tur aralığı) eşit zaman
    // aralıklarıyla N+1 noktaya yeniden örneklenir (Hermite interpolasyon) ve tüp bu
    // noktalardan kurulur; böylece pencere sınırları tam ve eğri her turda düzgündür.
    const N = 1500;
    const pts = [];
    for (let k = 0; k <= N; k++) {
      const tk = t0 + (t1 - t0) * k / N;
      let q;
      if (tk <= ts[0]) q = samples.r[0];
      else if (tk >= totalT) q = samples.r[n - 1];
      else q = interpolateStateAt(samples, tk).r;
      pts.push(new THREE.Vector3(q[0] / R, q[2] / R, -q[1] / R));
    }
    if (pts.length < 2) return;
    let maxR = 1;
    for (const p of pts) { const rn = p.length(); if (rn > maxR) maxR = rn; }
    this.orbitMaxR = maxR;
    // Kapalı tüp yalnızca TÜM simülasyon tek turluk ve başı sonu birleşen yörünge ise;
    // çok turlu veya pencereli görünümde eğri açık uçlu kurulur (kapalı eğri tekrarlanan
    // turları bozar).
    let closed = this.viewIsFull && singleLoop && pts[0].distanceTo(pts[pts.length - 1]) < Math.max(1e-4, maxR * 2e-3);
    if (closed && pts.length > 3 && pts[0].distanceTo(pts[pts.length - 1]) < Math.max(1e-5, maxR * 1e-3)) pts.pop();
    const curve = new THREE.CatmullRomCurve3(pts, closed, 'centripetal', 0.5);
    const segs = Math.min(2600, Math.max(160, pts.length * 2));
    this.orbitPointCount = pts.length;
    this.orbitClosed = closed;
    const tubeR = Math.max(0.0065, Math.min(0.09, maxR * 0.0014));
    try {
      const tubeGeo = new THREE.TubeGeometry(curve, segs, tubeR, 8, closed);
      const tubeMat = new THREE.MeshBasicMaterial({ color: 0xff8a4c, transparent: true, opacity: 0.92 });
      const tube = new THREE.Mesh(tubeGeo, tubeMat);
      tube.name = 'OrbitTube';
      this.orbitGroup.add(tube);
      // ince parlak çekirdek (CAD vurgusu)
      const coreGeo = new THREE.BufferGeometry().setFromPoints(pts);
      const coreMat = new THREE.LineBasicMaterial({ color: 0xffd7b8, transparent: true, opacity: 0.85 });
      this.orbitGroup.add(closed ? new THREE.LineLoop(coreGeo, coreMat) : new THREE.Line(coreGeo, coreMat));
    } catch (e) {
      const geo = new THREE.BufferGeometry().setFromPoints(pts);
      this.orbitGroup.add(closed ? new THREE.LineLoop(geo, new THREE.LineBasicMaterial({ color: 0xff8a4c })) : new THREE.Line(geo, new THREE.LineBasicMaterial({ color: 0xff8a4c })));
    }
    // seyrek örnek noktaları (CAD izi hissi)
    const dotEvery = Math.max(1, Math.floor(pts.length / 36));
    const dotGeo = new THREE.BufferGeometry().setFromPoints(pts.filter((_, i) => i % dotEvery === 0));
    this.orbitGroup.add(new THREE.Points(dotGeo, new THREE.PointsMaterial({ color: 0xffd0a8, size: 2.2, sizeAttenuation: false, transparent: true, opacity: 0.8 })));
  }

  _rebuildGroundTrack(result, planet) {
    this.groundTrackGroup.clear();
    this._groundTrackPoints = null;
    if (!planet.isRotating || Math.abs(planet.omega) < 1e-15) return;
    const R = planet.radius, w = planet.omega;
    const t = result.samples.t, r = result.samples.r;
    const i0 = this.viewIndexStart || 0, i1 = Math.min(t.length - 1, this.viewIndexEnd === undefined ? t.length - 1 : this.viewIndexEnd);
    const step = Math.max(1, Math.floor((i1 - i0 + 1) / 1600));
    const pts = [];
    const surf = (dir) => { const rs = planet.surfaceRadiusDir(dir); return [dir[0] * rs * 1.006, dir[1] * rs * 1.006, dir[2] * rs * 1.006]; };
    for (let i = i0; i <= i1; i += step) {
      const ang = -w * t[i];
      const c = Math.cos(ang), s = Math.sin(ang);
      const x = r[i][0] * c - r[i][1] * s;
      const y = r[i][0] * s + r[i][1] * c;
      const z = r[i][2];
      const rn = Math.hypot(x, y, z);
      const p = surf([x / rn, y / rn, z / rn]);
      pts.push(toThree(p).divideScalar(R));
    }
    if (pts.length < 2) return;
    const geo = new THREE.BufferGeometry().setFromPoints(pts);
    const line = new THREE.Line(geo, new THREE.LineBasicMaterial({ color: 0x7ee787, transparent: true, opacity: 0.7 }));
    this.groundTrackGroup.add(line);
    this._groundTrackPoints = pts;
  }

  setLayers(layers) {
    this.layers = { ...this.layers, ...layers };
    this.planetGroup.visible = this.layers.planet;
    this.orbitGroup.visible = this.layers.orbit;
    this.trailGroup.visible = this.layers.trail;
    this.vectorGroup.visible = this.layers.velocity;
    this.soiGroup.visible = this.layers.soi;
    this.apsidesGroup.visible = this.layers.apsides;
    this.groundTrackGroup.visible = this.layers.groundTrack;
    this.starsGroup.visible = this.layers.stars;
    this.markersGroup.visible = this.layers.orbit || this.layers.apsides;
  }

  /**
   * Sahne (atalet) çerçevesindeki bir fizik vektörünü gezegenin gövde çerçevesine (t = 0 yönelimi)
   * çevirir. Görsel dönüş +ω·t olduğundan ters dönüş Y ekseni etrafında −ω·t'dir.
   * Vektörler için de (normalize etmeden) kullanılabilir.
   */
  inertialToBody(vPhys) {
    const a = this.spinAngle || 0;
    const x = vPhys[0], y = vPhys[1], z = vPhys[2];
    if (Math.abs(a) < 1e-15) return [x, y, z];
    const c = Math.cos(a), s = Math.sin(a);
    // Three.js: (X,Y,Z) = (x, z, −y)
    const X = x, Y = z, Z = -y;
    const Xb = X * c - Z * s, Zb = X * s + Z * c;
    return [Xb, -Zb, Y];
  }

  /** Zamana göre gezegen dönüşü, top konumu, hız oku, iz drawRange güncelle. */
  updateAtTime(t, rPhys, vPhys, sampleIndexFloat, speedRef) {
    const R = this.planet ? this.planet.radius : 1;
    const posScene = toThree(rPhys).divideScalar(R);
    this.ball.position.copy(posScene);
    // --- görsel dönüş: gövde çerçevesine sabit olan her şey (yüzey dokusu, başlangıç halkası,
    // yer izi) fiziksel olarak doğru yönde (+ω·t, Three.js'te +Y ekseni) döner.
    const omega = this.planet ? (this.planet.omega || 0) : 0;
    const ang = omega * t;
    this.spinAngle = ang;
    this.planetGroup.rotation.y = ang;
    this.launchGroup.rotation.y = ang;
    this.groundTrackGroup.rotation.y = ang;
    // trail draw range (index oransal)
    if (this.trailLine) {
      const n = this.samplesScene.length;
      const i0 = this.viewIndexStart || 0;
      const iLast = Math.min(n - 1, this.viewIndexEnd === undefined ? n - 1 : this.viewIndexEnd);
      const idx = Math.max(i0, Math.min(iLast, Math.round(sampleIndexFloat)));
      this.trailLine.geometry.setDrawRange(i0, idx - i0 + 1);
    }
    if (this.velocityArrow) {
      const sp = Math.hypot(vPhys[0], vPhys[1], vPhys[2]);
      if (sp > 1e-12) {
        const dir = new THREE.Vector3(vPhys[0], vPhys[2], -vPhys[1]).normalize();
        const ratio = sp / Math.max(speedRef, 1e-9);
        const len = 0.46 * Math.max(0.3, Math.min(2.2, ratio));
        this.velocityArrow.position.copy(posScene);
        this.velocityArrow.setDirection(dir);
        this.velocityArrow.setLength(len, len * 0.22, len * 0.12);
      }
    }
  }

  setCameraMode(mode) {
    this.cameraMode = mode;
    this._applyCameraMode(true);
  }
  _applyCameraMode(reset = false) {
    const mode = this.cameraMode;
    this.controls.enabled = mode === 'free' || mode === 'follow';
    this.controls.enablePan = mode === 'free' || mode === 'follow';
    if (mode === 'auto') {
      this.controls.enabled = false;
      if (reset) { const d = this._fitDistance(); const dir = new THREE.Vector3(0.55, 0.38, 0.74).normalize(); this.camera.position.copy(dir.multiplyScalar(d)); this.controls.target.set(0, 0, 0); this.camera.lookAt(0, 0, 0); }
    } else if (mode === 'fixed') {
      this.controls.enabled = false;
      if (reset) { this.controls.target.set(0, 0, 0); this.camera.position.set(2.2, 1.4, 3.0).setLength(3.6); this.camera.lookAt(0, 0, 0); }
    } else if (mode === 'follow') {
      this.controls.enabled = true;
      const ball = this.ball.position.clone();
      if (reset) {
        this.controls.target.copy(ball);
        this.camera.position.copy(ball.clone().add(new THREE.Vector3(0.6, 0.35, 1.3).multiplyScalar(Math.max(0.55, Math.min(2.0, this.orbitMaxR * 0.25)))));
      }
      this._lastFollowBall.copy(ball);
    } else if (mode === 'free') {
      this.controls.enabled = true;
      if (reset) { this.controls.target.set(0, 0, 0); const d = Math.min(this._fitDistance(), 8); this.camera.position.set(0.55, 0.38, 0.74).normalize().multiplyScalar(d); }
    }
    this.controls.update();
  }
  _fitDistance() {
    const fov = this.camera.fov * Math.PI / 180;
    const aspect = this.camera.aspect || 1;
    const eff = Math.min(fov, 2 * Math.atan(Math.tan(fov / 2) * aspect));
    const R = Math.max(1.02, this.orbitMaxR) * 1.12;
    return R / Math.sin(eff / 2);
  }
  fitView(instant = false) {
    if (this.cameraMode === 'follow') { this._applyCameraMode(true); return; }
    this.controls.target.set(0, 0, 0);
    const d = this._fitDistance();
    const curDir = this.camera.position.clone().sub(this.controls.target).normalize();
    if (!Number.isFinite(curDir.x) || curDir.length() < 0.1) curDir.set(0.55, 0.38, 0.74).normalize();
    if (instant || this.cameraMode === 'auto' || this.cameraMode === 'free') this.camera.position.copy(curDir.multiplyScalar(d));
    this.camera.lookAt(0, 0, 0);
    this.controls.update();
  }

  updateCamera(dt, ballPosScene) {
    const mode = this.cameraMode;
    if (mode === 'auto') {
      const dTarget = this._fitDistance();
      const dir = this.camera.position.clone().normalize();
      const cur = this.camera.position.length();
      const alpha = 1 - Math.exp(-dt * 4.0);
      const next = Math.exp(Math.log(cur) * (1 - alpha) + Math.log(dTarget) * alpha);
      this.camera.position.copy(dir.multiplyScalar(next));
      this.controls.target.set(0, 0, 0);
      this.camera.lookAt(0, 0, 0);
    } else if (mode === 'fixed') {
      // kullanıcı gezegene sabit: yumuşakça 3.6R mesafeye yaklaş; yön korunur
      const dir = this.camera.position.clone().normalize();
      const cur = this.camera.position.length();
      const alpha = 1 - Math.exp(-dt * 3.0);
      const next = cur * (1 - alpha) + 3.6 * alpha;
      this.camera.position.copy(dir.multiplyScalar(next));
      this.controls.target.set(0, 0, 0);
      this.camera.lookAt(0, 0, 0);
    } else if (mode === 'follow') {
      const delta = ballPosScene.clone().sub(this._lastFollowBall);
      this.camera.position.add(delta);
      this.controls.target.copy(ballPosScene);
      this._lastFollowBall.copy(ballPosScene);
      this.controls.update();
    } else {
      this.controls.update();
    }
  }

  // --- seçim / sürükle-bırak için ---
  _setPointer(clientX, clientY) {
    const rect = this.renderer.domElement.getBoundingClientRect();
    this.pointer.x = ((clientX - rect.left) / rect.width) * 2 - 1;
    this.pointer.y = -((clientY - rect.top) / rect.height) * 2 + 1;
    this.raycaster.setFromCamera(this.pointer, this.camera);
  }
  pickPlanet(clientX, clientY) {
    this._setPointer(clientX, clientY);
    const hits = this.raycaster.intersectObject(this.planetMesh, false);
    if (!hits.length) return null;
    const p = hits[0].point;
    // yüzey noktasını gezegen ölçeğine göre normalize et (elipsoit için ters ölçek)
    const R = this.planet ? this.planet.radius : 1;
    const phys = [p.x, -p.z, p.y]; // R biriminde
    return { pointScene: p.clone(), dirPhys: normalize(phys), pointPhys: phys.map((v) => v * R) };
  }
  planeHit(clientX, clientY, throughScene) {
    this._setPointer(clientX, clientY);
    const n = new THREE.Vector3();
    this.camera.getWorldDirection(n);
    const plane = new THREE.Plane().setFromNormalAndCoplanarPoint(n, throughScene);
    const hit = new THREE.Vector3();
    const ok = this.raycaster.ray.intersectPlane(plane, hit);
    return ok ? hit : null;
  }
  setLaunchPreview(startPhys, dirPhys, visible) {
    // launchGroup içinde launchPad + ok
    for (const c of [...this.launchGroup.children]) if (c.userData.preview) this.launchGroup.remove(c);
    if (!visible) return;
    const R = this.planet ? this.planet.radius : 1;
    const p = toThree(startPhys).divideScalar(R);
    const d = new THREE.Vector3(dirPhys[0], dirPhys[2], -dirPhys[1]).normalize();
    const arrow = new THREE.ArrowHelper(d, p, 0.55, 0xf5c451, 0.14, 0.08);
    arrow.userData.preview = true;
    this.launchGroup.add(arrow);
  }
  setLaunchPad(physDir, visible = true) {
    if (!this.launchPad) return;
    this.launchPad.visible = visible;
  }
  setDragMode(on) {
    this.dragMode = on;
    this.renderer.domElement.style.cursor = on ? 'crosshair' : 'grab';
    if (on) { this.controls.enabled = false; }
    else { this.controls.enabled = this.cameraMode === 'free' || this.cameraMode === 'follow'; }
  }

  render(dt) {
    this.renderer.render(this.scene, this.camera);
  }
  screenshotDataURL() {
    this.renderer.render(this.scene, this.camera);
    return this.renderer.domElement.toDataURL('image/png');
  }
  exportGLB(callback) {
    const exporter = new GLTFExporter();
    // yıldız alanını dışa aktarmadan geçici kopya sahne kur
    const group = new THREE.Group();
    group.name = 'OrbitCAD_Scene';
    const addCopy = (src, name) => {
      if (!src.visible) return;
      const c = src.clone(true);
      c.name = name;
      group.add(c);
    };
    addCopy(this.planetGroup, 'Planet'); addCopy(this.orbitGroup, 'Orbit'); addCopy(this.trailGroup, 'Trail');
    addCopy(this.markersGroup, 'EventMarkers'); addCopy(this.apsidesGroup, 'Apsides'); addCopy(this.soiGroup, 'SOI');
    addCopy(this.ball, 'Ball');
    exporter.parse(group, (res) => callback(res), (err) => callback(null, err), { binary: true });
  }
}
