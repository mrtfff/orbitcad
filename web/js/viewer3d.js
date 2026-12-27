// Three.js 3B görüntüleyici — OrbitCAD sahnesi, katmanlar, kamera modları, seçim ve dışa aktarım
import * as THREE from 'three';
import { OrbitControls } from 'three/addons/controls/OrbitControls.js';
import { GLTFExporter } from 'three/addons/exporters/GLTFExporter.js';
import { norm, normalize, cross } from './constants.js';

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
    this.planetMesh = new THREE.Mesh(new THREE.SphereGeometry(1, 72, 48), new THREE.MeshStandardMaterial({ color: 0x2f6fb3, roughness: 0.62, metalness: 0.12, emissive: 0x08182c, emissiveIntensity: 0.55 }));
    this.planetMesh.name = 'Planet';
    this.planetWire = new THREE.Mesh(new THREE.SphereGeometry(1.003, 36, 24), new THREE.MeshBasicMaterial({ color: 0x8fd4ff, wireframe: true, transparent: true, opacity: 0.11, depthWrite: false }));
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

  resize() {
    const w = this.container.clientWidth || 1, h = this.container.clientHeight || 1;
    this.renderer.setSize(w, h, false);
    this.camera.aspect = w / h;
    this.camera.updateProjectionMatrix();
  }

  /** Yeni simülasyon sonucunu sahneye yükle. */
  setResult(result, planet) {
    this.result = result;
    this.planet = planet;
    const R = planet.radius;
    const samples = result.samples;
    const n = samples.t.length;
    this.samplesScene = [];
    let maxR = 1;
    for (let i = 0; i < n; i++) {
      const q = samples.r[i];
      const v = new THREE.Vector3(q[0] / R, q[2] / R, -q[1] / R);
      this.samplesScene.push(v);
      const rn = Math.hypot(q[0], q[1], q[2]) / R;
      if (rn > maxR) maxR = rn;
    }
    this.orbitMaxR = maxR;
    this._lastFollowBall.copy(this.samplesScene[0]);

    // --- gezegen ölçeği
    this.planetMesh.scale.set(planet.equatorialRadius / R, planet.polarRadius / R, planet.equatorialRadius / R);
    this.planetWire.scale.copy(this.planetMesh.scale);
    this.equatorLine.scale.set(planet.equatorialRadius / R, 1, planet.equatorialRadius / R);
    // renk: preset/gezegen adına göre hafif varyasyon
    const name = (planet.name || '').toLowerCase();
    let col = 0x2f6fb3;
    if (name.includes('ay')) col = 0x8b97a8; else if (name.includes('mars')) col = 0xb65a3a; else if (name.includes('jüpiter') || name.includes('jupiter')) col = 0xb78b67;
    else if (name.includes('venüs') || name.includes('venus')) col = 0xc9a56b; else if (name.includes('merkür')) col = 0x8c8278; else if (name.includes('kaya') || name.includes('gezengenek')) col = 0x7c8b9c;
    else if (name.includes('buz')) col = 0x9fd4e8; else if (name.includes('demir')) col = 0x8792a1; else if (name.includes('satürn')) col = 0xc7ad7a;
    this.planetMesh.material.color.setHex(col);
    this.ballVisualRadius = 0.042;

    // --- tam yörünge tüpü
    this._rebuildOrbitTube(result, planet);
    // --- uçulan iz (line, drawRange ile güncellenir)
    const pos = new Float32Array(n * 3);
    for (let i = 0; i < n; i++) { const p = this.samplesScene[i]; pos[i * 3] = p.x; pos[i * 3 + 1] = p.y; pos[i * 3 + 2] = p.z; }
    const trailGeo = new THREE.BufferGeometry();
    trailGeo.setAttribute('position', new THREE.BufferAttribute(pos, 3));
    trailGeo.setDrawRange(0, 1);
    this.trailLine = new THREE.Line(trailGeo, new THREE.LineBasicMaterial({ color: 0x51d6ff, transparent: true, opacity: 0.95 }));
    this.trailGroup.clear(); this.trailGroup.add(this.trailLine);

    // --- apsis işaretleri
    this.apsidesGroup.clear();
    const el = result.initial_elements;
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
    const addEventMarker = (te, color) => {
      if (te === null || te === undefined) return;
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

    // --- başlangıç topu konumu / kamera
    this.ball.position.copy(this.samplesScene[0]);
    this.ball.scale.setScalar(this.ballVisualRadius * Math.max(1, Math.min(1.8, this.orbitMaxR * 0.35)));
    this.ballGlow.scale.setScalar(4.2);
    this.setLayers(this.layers);
    this.fitView(true);
    this._applyCameraMode(true);
  }

  _rebuildOrbitTube(result, planet) {
    this.orbitGroup.clear();
    const n = this.samplesScene.length;
    const R = planet.radius;
    const el = result.initial_elements;
    const ts = result.samples.t;
    const total = ts[n - 1];
    // Çok turlu bağlı yörüngede tüp için yalnızca ilk turu kullan (tekrarlanan turlar
    // CatmullRom tüpünü kendi üzerine kapatıp bozar); diğer durumlarda tüm iz.
    let iEnd = n - 1;
    let closed = false;
    if (el.period !== null && el.period > 0 && total > el.period * 1.002) {
      let k = 0;
      while (k + 1 < n && ts[k + 1] <= el.period * (1 + 1e-7)) k++;
      iEnd = Math.max(2, k);
      closed = true;
    }
    const idx = [];
    const step = Math.max(1, Math.floor((iEnd + 1) / 1400));
    for (let i = 0; i <= iEnd; i += step) idx.push(i);
    if (idx[idx.length - 1] !== iEnd) idx.push(iEnd);
    let pts = idx.map((i) => this.samplesScene[i].clone());
    if (pts.length < 2) return;
    if (!closed) closed = pts[0].distanceTo(pts[pts.length - 1]) < Math.max(1e-6, this.orbitMaxR * 1e-4);
    if (closed) {
      // kapalı eğride başlangıç noktasını sonda tekrarlama
      if (pts.length > 3 && pts[0].distanceTo(pts[pts.length - 1]) < Math.max(1e-5, this.orbitMaxR * 1e-3)) pts.pop();
    }
    const curve = new THREE.CatmullRomCurve3(pts, closed, 'centripetal', 0.5);
    const segs = Math.min(2400, Math.max(160, pts.length * 2));
    const tubeR = Math.max(0.0065, Math.min(0.09, this.orbitMaxR * 0.0014));
    try {
      const tubeGeo = new THREE.TubeGeometry(curve, segs, tubeR, 8, closed);
      const tubeMat = new THREE.MeshBasicMaterial({ color: 0xff8a4c, transparent: true, opacity: 0.92 });
      const tube = new THREE.Mesh(tubeGeo, tubeMat);
      tube.name = 'OrbitTube';
      this.orbitGroup.add(tube);
      // ince parlak çekirdek (CAD vurgusu)
      const core = new THREE.LineLoop(new THREE.BufferGeometry().setFromPoints(pts), new THREE.LineBasicMaterial({ color: 0xffd7b8, transparent: true, opacity: 0.85 }));
      if (!closed) { core.geometry.dispose(); this.orbitGroup.add(new THREE.Line(new THREE.BufferGeometry().setFromPoints(pts), core.material)); }
      else this.orbitGroup.add(core);
    } catch (e) {
      const geo = new THREE.BufferGeometry().setFromPoints(pts);
      this.orbitGroup.add(new THREE.Line(closed ? new THREE.LineLoop(geo, new THREE.LineBasicMaterial({ color: 0xff8a4c })) : new THREE.Line(geo, new THREE.LineBasicMaterial({ color: 0xff8a4c }))));
    }
    // seyrek örnek noktaları (CAD izi hissi)
    const dotGeo = new THREE.BufferGeometry().setFromPoints(pts.filter((_, i) => i % Math.max(1, Math.floor(pts.length / 36)) === 0));
    this.orbitGroup.add(new THREE.Points(dotGeo, new THREE.PointsMaterial({ color: 0xffd0a8, size: 2.2, sizeAttenuation: false, transparent: true, opacity: 0.8 })));
  }

  _rebuildGroundTrack(result, planet) {
    this.groundTrackGroup.clear();
    this._groundTrackPoints = null;
    if (!planet.isRotating || Math.abs(planet.omega) < 1e-15) return;
    const R = planet.radius, w = planet.omega;
    const t = result.samples.t, r = result.samples.r;
    const n = t.length;
    const step = Math.max(1, Math.floor(n / 1600));
    const pts = [];
    const surf = (dir) => { const rs = planet.surfaceRadiusDir(dir); return [dir[0] * rs * 1.006, dir[1] * rs * 1.006, dir[2] * rs * 1.006]; };
    for (let i = 0; i < n; i += step) {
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
    const line = new THREE.Line(geo, new THREE.LineBasicMaterial({ color: 0x7ee787, transparent: true, opacity: 0.9 }));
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

  /** Zamana göre top konumu, hız oku, iz drawRange güncelle. */
  updateAtTime(t, rPhys, vPhys, sampleIndexFloat, speedRef) {
    const R = this.planet ? this.planet.radius : 1;
    const posScene = toThree(rPhys).divideScalar(R);
    this.ball.position.copy(posScene);
    // trail draw range (index oransal)
    if (this.trailLine) {
      const n = this.samplesScene.length;
      const idx = Math.max(0, Math.min(n - 1, Math.round(sampleIndexFloat)));
      this.trailLine.geometry.setDrawRange(0, idx + 1);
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
