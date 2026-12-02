// Máquinas hechas a medida para la figura «La auditoría de la prueba de Alpöge».
// Solo geometría y animación: ningún número sale de aquí. Los textos de las etiquetas llegan desde
// datos.js / datos-en.js (cada máquina los recibe en su spec), y cada cifra tiene su fuente allá.
//
// Se registran en el MACHINES del motor (~/Projects/explain-in-3d/engine/machines.js) al importarse
// este archivo desde el archivo de datos; el motor las busca por `type` al entrar a cada sala.
// Las rutas relativas suponen que el motor vive al lado de este repo: ~/Projects/explain-in-3d.
//
//   mesa      la memoria como una mesa: una copiadora deja cajas en la mesa, cuando se llena caen al piso
//             (el disco, lento) y al final una caja queda quieta en el aire (TC019-b2)
//   maleta    una maleta con 3 bolsillos y trampas sembradas; cada paso cambia de guardián según `mode`
//             (siembra · viaje = #print axioms · rayos = todo el entorno · profe = leanchecker) (TC020)
//   estante   la lista de «lo ya copiado» de lean4export: se llena hasta 3 de cada 4 casillas, aparece
//             la lista del doble de grande y nada más se mueve (TC021)
//   semaforo  un tablero de pendientes con luces de colores (rojo, amarillo, verde)
//   candado   el `lock` del motor, con el letrero en `etiqueta` (no en `text`)
import * as THREE from "three";
import { box, cyl, at, onFloor, group, label, sheet, lamp, lampOn, ease, seg, lerp, LO, ACCENT, PAPER } from "../../../../explain-in-3d/engine/kit3d.js";
import { MACHINES } from "../../../../explain-in-3d/engine/machines.js";

const ROJO = 0xc8442f, AMARILLO = 0xe2a72e, VERDE = 0x4f9a5a;
const COLORES = { rojo: ROJO, amarillo: AMARILLO, verde: VERDE, red: ROJO, amber: AMARILLO, yellow: AMARILLO, green: VERDE };

function luz(color, r = 0.1) {
  const m = new THREE.Mesh(new THREE.SphereGeometry(r, 16, 12), new THREE.MeshStandardMaterial({ color: PAPER, roughness: 0.4, emissive: 0x000000 }));
  m.castShadow = true;
  m.userData.on = (on, k = 1) => { m.material.color.setHex(on ? color : PAPER); m.material.emissive.setHex(on ? color : 0); m.material.emissiveIntensity = on ? 0.55 * k : 0; };
  return m;
}

function tijeras() {
  const g = group();
  const m = new THREE.MeshStandardMaterial({ color: ACCENT, roughness: 0.6 });
  for (const x of [-0.055, 0.055]) { const r = new THREE.Mesh(new THREE.TorusGeometry(0.06, 0.017, 8, 20), m); r.position.set(x, -0.12, 0); r.castShadow = true; g.add(r); }
  for (const s of [-1, 1]) { const b = box(0.028, 0.26, 0.018, ACCENT); b.position.set(s * 0.02, 0.05, 0); b.rotation.z = s * 0.12; g.add(b); }
  return g;
}
function hoja() {
  const s = sheet(0.26, 0.34, 0.02);
  s.rotation.x = Math.PI / 2;
  s.material.color.setHex(0xf3c6ae);
  return group(s);
}

// ---------------------------------------------------------------- mesa
MACHINES.mesa = function mesa({ mesa = "mesa", piso = "piso", copia = "copia", quieto = "sin avanzar" }) {
  const g = group();
  const cop = group(onFloor(box(0.8, 0.95, 0.9), 0, 0, 0, 0.95), onFloor(box(0.5, 0.06, 0.5, ACCENT), 0, 0.95, 0, 0.06));
  cop.position.set(-1.75, 0, 0); g.add(cop);
  const cl = label(copia, { w: 0.95, h: 0.26, size: 46, bold: true }); cl.position.set(-1.75, 0.55, 0.46); g.add(cl);
  // la mesa
  g.add(onFloor(box(1.7, 0.08, 1.2), -0.15, 0.95, 0, 0.08));
  for (const [x, z] of [[-0.9, -0.5], [0.6, -0.5], [-0.9, 0.5], [0.6, 0.5]]) g.add(onFloor(cyl(0.035, 0.95, 8), x, 0, z, 0.95));
  const ml = label(mesa, { w: 1.6, h: 0.26, size: 52, bold: true }); ml.position.set(-0.15, 0.82, 0.62); g.add(ml);
  // el piso (disco): una lámina gris a la derecha
  g.add(onFloor(box(1.5, 0.04, 1.4, LO), 1.55, 0, 0, 0.04));
  const pl = label(piso, { w: 1.5, h: 0.28, size: 52, bold: true }); pl.rotation.x = -Math.PI / 2; pl.position.set(1.55, 0.05, 0.9); g.add(pl);
  const aviso = label(quieto, { w: 1.8, h: 0.3, size: 56, color: "#e8692c", bold: true }); aviso.position.set(1.55, 1.9, 0); g.add(aviso);
  const l = lamp(0.09); l.position.set(-1.75, 1.15, 0.3); g.add(l);
  // 12 cajas en la mesa (rápido) y 9 en el piso (cada vez más lento); la última queda en el aire
  const targets = [];
  for (let i = 0; i < 12; i++) targets.push([-0.75 + (i % 4) * 0.4, 1.03, -0.35 + Math.floor(i / 4) * 0.35, 0.04 + i * 0.03]);
  for (let j = 0; j < 9; j++) targets.push([1.05 + (j % 3) * 0.45, 0.04, -0.45 + Math.floor(j / 3) * 0.45, 0.42 + j * 0.05 + j * j * 0.002]);
  const cajas = targets.map(() => { const c = box(0.28, 0.24, 0.28); g.add(c); return c; });
  const from = new THREE.Vector3(-1.75, 1.05, 0);
  return {
    obj: g, w: 4.6,
    anim: (p) => {
      const stuck = p > 0.86;
      cajas.forEach((c, i) => {
        const [x, y, z, t0] = targets[i];
        const last = i === cajas.length - 1;
        let q = seg(p, t0, t0 + (i < 12 ? 0.05 : 0.09));
        if (last) q = Math.min(q, 0.55); // se queda a mitad de camino: el atasco
        c.visible = p > t0;
        c.position.set(lerp(from.x, x, q), lerp(from.y, y + 0.12, q) + Math.sin(q * Math.PI) * 0.7, lerp(from.z, z, q));
        c.material.color.setHex(i < 12 ? PAPER : 0xd8d6cd);
      });
      aviso.visible = stuck;
      lampOn(l, p > 0 && p < 1 ? (stuck ? Math.sin(p * 90) > 0 : true) : false);
    },
  };
};

// ---------------------------------------------------------------- maleta
MACHINES.maleta = function maleta({ bolsillos = ["T1", "T2", "T3"], cosas = ["tijeras", "tijeras", "hoja"] }) {
  const g = group(onFloor(box(3.6, 0.15, 1.8, LO), 0, 0, 0, 0.15));
  g.add(onFloor(box(2.2, 1.3, 0.6), 0, 0.15, -0.15, 1.3));
  for (const x of [-0.35, 0.35]) g.add(onFloor(cyl(0.035, 0.3, 8), x, 1.45, -0.15, 0.3));
  const asa = onFloor(box(0.82, 0.07, 0.08), 0, 1.75, -0.15, 0.07); g.add(asa);
  const X = [-0.72, 0, 0.72];
  const items = [], luces = [];
  X.forEach((x, i) => {
    g.add(onFloor(box(0.6, 0.5, 0.1, LO), x, 0.35, 0.2, 0.5));
    const t = label(bolsillos[i] || "", { w: 0.5, h: 0.18, size: 52, bold: true }); t.position.set(x, 0.55, 0.252); g.add(t);
    const it = (cosas[i] === "hoja" || cosas[i] === "sheet") ? hoja() : tijeras();
    it.position.set(x, 0.82, 0.2); g.add(it); items.push(it);
    const lz = lamp(0.06); lz.position.set(x + 0.22, 0.92, 0.27); g.add(lz); luces.push(lz);
  });
  // arco de rayos X (todo el entorno), que barre de izquierda a derecha
  const arco = group(onFloor(box(0.08, 2.1, 0.08), 0, 0, -0.75, 2.1), onFloor(box(0.08, 2.1, 0.08), 0, 0, 0.75, 2.1), onFloor(box(0.14, 0.12, 1.64), 0, 2.1, 0, 0.12));
  const velo = new THREE.Mesh(new THREE.PlaneGeometry(1.5, 2.0), new THREE.MeshBasicMaterial({ color: ACCENT, transparent: true, opacity: 0.0, side: THREE.DoubleSide, depthWrite: false }));
  velo.rotation.y = Math.PI / 2; velo.position.y = 1.1; velo.raycast = () => {}; arco.add(velo);
  arco.position.x = -1.65; g.add(arco);
  // lupa sobre el asa (lo que usa el viaje)
  const lupa = new THREE.Mesh(new THREE.TorusGeometry(0.26, 0.035, 10, 28), new THREE.MeshStandardMaterial({ color: ACCENT, emissive: ACCENT, emissiveIntensity: 0.3 }));
  lupa.rotation.x = Math.PI / 2; lupa.visible = false; g.add(lupa);
  // sello del profe
  const sello = onFloor(box(0.3, 0.14, 0.3, ACCENT), 0, 0, 0, 0.14); sello.visible = false; g.add(sello);
  const visto = new Set();
  const pintar = (sembrado) => items.forEach((it, i) => {
    const up = visto.has(i);
    it.visible = sembrado;
    it.position.y = up ? 1.55 + i * 0.0 : 0.82;
    lampOn(luces[i], up);
    it.traverse((o) => { if (o.isMesh && o.material?.emissive) { o.material.emissive.setHex(up ? ACCENT : 0); o.material.emissiveIntensity = up ? 0.35 : 0; } });
  });
  // Cada paso es un guardián distinto y muestra solo lo que ESE guardián ve; al terminar los tres pasos,
  // la maleta queda con las 3 trampas afuera: lo que ven los guardianes juntos.
  return {
    obj: g, w: 3.8,
    anim: (p, step) => {
      const mode = step?.mode;
      lupa.visible = false; sello.visible = false; velo.material.opacity = 0; arco.position.x = -1.65;
      if (mode === "siembra") {
        items.forEach((it, i) => { const q = ease(seg(p, 0.1 + i * 0.25, 0.3 + i * 0.25)); it.visible = q > 0; it.position.y = lerp(2.2, 0.82, q); lampOn(luces[i], false); it.traverse((o) => { if (o.isMesh && o.material?.emissive) o.material.emissive.setHex(0); }); });
        return;
      }
      visto.clear();
      if (mode === "viaje") {
        lupa.visible = p > 0 && p < 1;
        lupa.position.set(Math.sin(p * Math.PI * 4) * 0.3, 2.05 + Math.sin(p * Math.PI * 8) * 0.05, -0.15);
      } else if (mode === "rayos") {
        arco.position.x = lerp(-1.65, 1.65, ease(seg(p, 0.05, 0.85)));
        velo.material.opacity = p > 0 && p < 1 ? 0.16 : 0;
        (step.finds || []).forEach((i) => { if (arco.position.x > X[i]) visto.add(i); });
      } else if (mode === "profe") {
        const i = (step.finds || [2])[0];
        const q = seg(p, 0.15, 0.45), r = seg(p, 0.45, 0.6);
        sello.visible = p > 0.1 && p < 0.95;
        sello.position.set(X[i], lerp(2.6, 1.0, ease(q)) + r * 0.9, 0.2);
        if (p > 0.5) visto.add(i);
      } else if (p >= 1) {
        items.forEach((_, i) => visto.add(i));
      }
      pintar(mode ? true : p > 0);
    },
  };
};

// ---------------------------------------------------------------- estante
MACHINES.estante = function estante({ titulo = "lista", quieto = "sin avanzar", cols = 8, rows = 4 }) {
  const g = group(onFloor(box(2.0, 0.1, 1.3), -0.9, 0, 0, 0.1));
  const t = label(titulo, { w: 2.0, h: 0.28, size: 50, bold: true }); t.rotation.x = -Math.PI / 2; t.position.set(-0.9, 0.11, 0.85); g.add(t);
  const N = cols * rows, lleno = Math.round(N * 0.75);
  const cel = Array.from({ length: N }, (_, i) => { const c = onFloor(box(0.18, 0.16, 0.18), -1.75 + (i % cols) * 0.24, 0.1, -0.45 + Math.floor(i / cols) * 0.3, 0.16); g.add(c); return c; });
  // la lista nueva, el doble de grande, solo con aristas (todavía vacía)
  const nueva = group(onFloor(box(2.0, 0.1, 2.5), 1.35, 0, -0.6, 0.1));
  nueva.children[0].material.transparent = true; nueva.children[0].material.opacity = 0.25;
  const huecos = Array.from({ length: N * 2 }, (_, i) => { const c = onFloor(box(0.18, 0.02, 0.18, LO), 0.5 + (i % cols) * 0.24, 0.1, -1.65 + Math.floor(i / cols) * 0.3, 0.02); nueva.add(c); return c; });
  g.add(nueva);
  const mover = box(0.18, 0.16, 0.18, ACCENT); g.add(mover);
  const aviso = label(quieto, { w: 1.8, h: 0.3, size: 56, color: "#e8692c", bold: true }); aviso.position.set(0.3, 1.5, 0); g.add(aviso);
  const l = lamp(0.09); l.position.set(-1.9, 0.35, 0.55); g.add(l);
  return {
    obj: g, w: 4.4,
    anim: (p) => {
      const f = seg(p, 0.02, 0.55);
      cel.forEach((c, i) => { c.visible = i < lleno && f * lleno > i; c.material.color.setHex(i < lleno ? PAPER : 0xd8d6cd); });
      const grow = ease(seg(p, 0.58, 0.72));
      nueva.visible = grow > 0; nueva.scale.set(1, 1, Math.max(0.01, grow));
      huecos.forEach((h) => (h.visible = grow > 0.9));
      // una sola caja intenta pasar a la lista nueva, y casi no se mueve
      const q = seg(p, 0.72, 1) * 0.25;
      mover.visible = p > 0.72 && p < 1;
      mover.position.set(lerp(-1.75 + ((lleno - 1) % cols) * 0.24, 0.5, q), 0.3 + Math.sin(q * Math.PI) * 0.6, lerp(-0.45 + Math.floor((lleno - 1) / cols) * 0.3, -1.65, q));
      aviso.visible = p > 0.74;
      lampOn(l, p > 0 && p < 1 ? (p > 0.72 ? Math.sin(p * 90) > 0 : true) : false);
    },
  };
};

// ---------------------------------------------------------------- semaforo
MACHINES.semaforo = function semaforo({ items = [{ label: "pendiente", color: "amarillo" }] }) {
  const n = Math.min(items.length, 7), H = 0.5 + n * 0.42;
  const g = group(onFloor(box(2.9, H, 0.2), 0, 0, 0, H), onFloor(box(3.1, 0.12, 0.6, LO), 0, 0, 0, 0.12));
  const ls = items.slice(0, n).map((it, i) => {
    const y = 0.3 + (n - i) * 0.42;
    const l = luz(COLORES[it.color] ?? AMARILLO, 0.13); l.position.set(-1.2, y, 0.14); g.add(l);
    const t = label(it.label, { w: 2.3, h: 0.26, size: 56, align: "left" }); t.position.set(0.15, y, 0.105); g.add(t);
    return [l, it.color];
  });
  return {
    obj: g, w: 3.1,
    anim: (p) => ls.forEach(([l, c], i) => {
      const on = p >= (i + 1) / (n + 1);
      const rojo = c === "rojo" || c === "red";
      l.userData.on(on, rojo && p < 1 ? (Math.sin(p * 60) > 0 ? 1.2 : 0.5) : 1);
    }),
  };
};

// ---------------------------------------------------------------- candado
// El `lock` del motor usa `text` para su letrero, y `text` es también el texto de la ficha del puntero;
// este envoltorio toma el letrero de `etiqueta` para que la ficha pueda ser larga.
MACHINES.candado = function candado({ etiqueta = "" }) {
  return MACHINES.lock({ text: etiqueta });
};

export const COLORES_SEMAFORO = COLORES;
