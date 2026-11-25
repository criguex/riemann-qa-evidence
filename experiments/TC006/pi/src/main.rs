//! TC-006: π(x) exacto con dos algoritmos independientes.
//! Registro previo: prereg/TC006-pi-contra-li.md
//!
//! Uso:
//!   pi criba  <archivo_puntos> <tope> [mutante]   (criba segmentada de Eratóstenes, 2 hilos)
//!   pi lucy   <archivo_puntos> <tope> [mutante]   (Lucy_Hedgehog, 2 hilos sobre puntos)
//! Escribe en stdout una línea "x pi(x)" por punto con x <= tope.
//! mutante: "MS1" (criba) o "ML1" (Lucy). Sin mutante, el código es el registrado.

use std::env;
use std::fs;
use std::sync::atomic::{AtomicUsize, Ordering};
use std::sync::{Arc, Mutex};
use std::thread;

const L: u64 = 1 << 19; // números por segmento (par); solo se guardan los impares

fn isqrt(n: u64) -> u64 {
    let mut r = (n as f64).sqrt() as u64;
    while r * r > n {
        r -= 1;
    }
    while (r + 1) * (r + 1) <= n {
        r += 1;
    }
    r
}

fn primos_hasta(n: u64) -> Vec<u64> {
    let n = n as usize;
    let mut c = vec![true; n + 1];
    let mut v = Vec::new();
    for i in 2..=n {
        if c[i] {
            v.push(i as u64);
            let mut j = i * i;
            while j <= n {
                c[j] = false;
                j += i;
            }
        }
    }
    v
}

/// Resultado de un bloque: total de primos en [lo_bloque, hi_bloque) y, por punto,
/// la cuenta de primos en [lo_bloque, x].
struct Bloque {
    total: u64,
    parciales: Vec<(u64, u64)>,
}

fn criba_bloque(seg_ini: u64, seg_fin: u64, puntos: &[u64], base: &[u64], mutante: &str) -> Bloque {
    let mut buf = vec![0u8; (L / 2) as usize];
    let mut acum: u64 = 0; // primos impares en [seg_ini*L, ...) ya contados
    let mut parciales = Vec::new();
    for s in seg_ini..seg_fin {
        let lo = s * L;
        let hi = lo + L; // [lo, hi)
        for b in buf.iter_mut() {
            *b = 0;
        }
        if lo == 0 {
            buf[0] = 1; // el 1 no es primo
        }
        for &p in base.iter().skip(1) {
            // base[0] = 2, se omite: solo impares
            if p * p >= hi {
                break;
            }
            let mut m = std::cmp::max(p * p, ((lo + p - 1) / p) * p);
            if m % 2 == 0 {
                m += p;
            }
            let mut i = ((m - lo) / 2) as usize;
            let paso = p as usize;
            while i < buf.len() {
                buf[i] = 1;
                i += paso;
            }
        }
        // puntos dentro de [lo, hi)
        let pi = puntos.partition_point(|&x| x < lo);
        let pf = puntos.partition_point(|&x| x < hi);
        let mut ya = 0usize; // índice impar hasta el que se ha contado en este segmento
        let mut cuenta_seg: u64 = 0;
        for &x in &puntos[pi..pf] {
            let tope_idx = (((x - lo) + 1) >> 1) as usize; // impares con índice < tope_idx son <= x
            for k in ya..tope_idx {
                if buf[k] == 0 {
                    if !(mutante == "MS1" && lo > 0 && k == 0) {
                        cuenta_seg += 1;
                    }
                }
            }
            ya = tope_idx;
            parciales.push((x, acum + cuenta_seg));
        }
        for k in ya..buf.len() {
            if buf[k] == 0 {
                if !(mutante == "MS1" && lo > 0 && k == 0) {
                    cuenta_seg += 1;
                }
            }
        }
        acum += cuenta_seg;
    }
    Bloque { total: acum, parciales }
}

fn criba(puntos: &[u64], tope: u64, mutante: &str) -> Vec<(u64, u64)> {
    let puntos: Vec<u64> = puntos.iter().cloned().filter(|&x| x <= tope).collect();
    let nseg = (tope / L) + 1;
    let base = primos_hasta(isqrt(nseg * L) + 1);
    let hilos = 2u64;
    // bloques contiguos de segmentos, uno por hilo
    let por = (nseg + hilos - 1) / hilos;
    let mut asig = Vec::new();
    let mut a = 0;
    while a < nseg {
        asig.push((a, std::cmp::min(a + por, nseg)));
        a += por;
    }
    let base = Arc::new(base);
    let puntos_a = Arc::new(puntos.clone());
    let res: Arc<Mutex<Vec<(u64, Bloque)>>> = Arc::new(Mutex::new(Vec::new()));
    let mut hs = Vec::new();
    for (ini, fin) in asig {
        let base = base.clone();
        let pts = puntos_a.clone();
        let res = res.clone();
        let mu = mutante.to_string();
        hs.push(thread::spawn(move || {
            let b = criba_bloque(ini, fin, &pts, &base, &mu);
            res.lock().unwrap().push((ini, b));
        }));
    }
    for h in hs {
        h.join().unwrap();
    }
    let mut bloques = Arc::try_unwrap(res).ok().unwrap().into_inner().unwrap();
    bloques.sort_by_key(|b| b.0);
    let mut previo = 0u64;
    let mut salida = Vec::new();
    for (_, b) in bloques {
        for (x, c) in b.parciales {
            // el 2 cuenta para todo x >= 2
            salida.push((x, previo + c + if x >= 2 { 1 } else { 0 }));
        }
        previo += b.total;
    }
    salida.sort();
    salida
}

fn lucy(n: u64, mutante: &str) -> u64 {
    let r = isqrt(n) as usize;
    let mut small = vec![0u64; r + 2];
    let mut large = vec![0u64; r + 2];
    for i in 1..=r {
        small[i] = (i as u64) - 1;
        large[i] = if mutante == "ML1" { n / (i as u64) } else { n / (i as u64) - 1 };
    }
    for p in 2..=r {
        if small[p] == small[p - 1] {
            continue;
        }
        let sp = small[p - 1];
        let p2 = (p * p) as u64;
        let lim = std::cmp::min(r as u64, n / p2) as usize;
        for i in 1..=lim {
            let d = i * p;
            let t = if d <= r { large[d] } else { small[(n / (d as u64)) as usize] };
            large[i] -= t - sp;
        }
        let mut i = r;
        while (i as u64) >= p2 {
            small[i] -= small[i / p] - sp;
            i -= 1;
        }
    }
    large[1]
}

fn main() {
    let a: Vec<String> = env::args().collect();
    if a.len() < 4 {
        eprintln!("uso: pi criba|lucy <puntos> <tope> [MS1|ML1]");
        std::process::exit(64);
    }
    let modo = a[1].as_str();
    let mut puntos: Vec<u64> = fs::read_to_string(&a[2])
        .unwrap()
        .split_whitespace()
        .map(|s| s.parse().unwrap())
        .collect();
    puntos.sort();
    puntos.dedup();
    let tope: u64 = a[3].parse().unwrap();
    let mutante = if a.len() > 4 { a[4].as_str() } else { "" };
    match modo {
        "criba" => {
            for (x, c) in criba(&puntos, tope, mutante) {
                println!("{} {}", x, c);
            }
        }
        "lucy" => {
            let pts: Vec<u64> = puntos.iter().cloned().filter(|&x| x <= tope).collect();
            let sig = Arc::new(AtomicUsize::new(0));
            let res = Arc::new(Mutex::new(Vec::new()));
            let pts = Arc::new(pts);
            let mut hs = Vec::new();
            for _ in 0..2 {
                let (sig, res, pts) = (sig.clone(), res.clone(), pts.clone());
                let mu = mutante.to_string();
                hs.push(thread::spawn(move || loop {
                    let i = sig.fetch_add(1, Ordering::SeqCst);
                    if i >= pts.len() {
                        break;
                    }
                    let x = pts[pts.len() - 1 - i]; // de mayor a menor: los grandes primero
                    let v = lucy(x, &mu);
                    res.lock().unwrap().push((x, v));
                }));
            }
            for h in hs {
                h.join().unwrap();
            }
            let mut r = res.lock().unwrap().clone();
            r.sort();
            for (x, c) in r {
                println!("{} {}", x, c);
            }
        }
        _ => std::process::exit(64),
    }
}
