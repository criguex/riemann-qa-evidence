//! TC-007: criba segmentada de sigma(n) y desigualdad de Robin en f64 con margen.
//! Registro previo: prereg/TC007-robin-hasta-1e9.md
//!
//! Uso: robin <N> <desde> <epsilon> <archivo_consulta|-> <salida_json> [mutante]
//!   N           cribar n = 1..=N
//!   desde       el chequeo de Robin se hace para n >= desde (>= 2)
//!   epsilon     margen relativo: dudoso si |d| <= epsilon * sigma(n), d = sigma - e^g n ln ln n
//!   consulta    archivo con n (uno por línea, ordenados); se escribe sigma(n) en <salida>.consulta.tsv
//!   mutante     M1 (e^g = 1.70), M2 (sigma sin n), M3 (borde de segmento), M4 (sin factor rem>1)

use std::env;
use std::fs;
use std::sync::atomic::{AtomicU64, Ordering};
use std::sync::{Arc, Mutex};
use std::thread;

const SEG: u64 = 1 << 17;
const EG: f64 = 1.781072417990198; // e^gamma
const EG_M1: f64 = 1.70;

#[derive(Default)]
struct Acum {
    suma: u128,
    max_ratio: f64,
    max_n: u64,
    viol: u64,
    viol_lista: Vec<(u64, u64)>,
    dudosos: Vec<(u64, u64)>,
    consulta: Vec<(u64, u64)>,
}

fn main() {
    let a: Vec<String> = env::args().collect();
    if a.len() < 6 {
        eprintln!("uso: robin N desde epsilon consulta|- salida.json [M1|M2|M3|M4]");
        std::process::exit(64);
    }
    let n_max: u64 = a[1].parse().unwrap();
    let desde: u64 = a[2].parse().unwrap();
    let eps: f64 = a[3].parse().unwrap();
    let consulta: Vec<u64> = if a[4] == "-" {
        vec![]
    } else {
        fs::read_to_string(&a[4]).unwrap().split_whitespace().map(|s| s.parse().unwrap()).collect()
    };
    let salida = a[5].clone();
    let mu = if a.len() > 6 { a[6].clone() } else { String::new() };
    let eg = if mu == "M1" { EG_M1 } else { EG };
    assert!(desde >= 2);

    // primos hasta sqrt(N)
    let mut r = (n_max as f64).sqrt() as u64 + 2;
    while r * r > n_max + 2 * r {
        r -= 1;
    }
    let lim = r as usize + 1;
    let mut c = vec![true; lim + 1];
    let mut primos: Vec<u32> = Vec::new();
    for i in 2..=lim {
        if c[i] {
            primos.push(i as u32);
            let mut j = i * i;
            while j <= lim {
                c[j] = false;
                j += i;
            }
        }
    }
    let primos = Arc::new(primos);
    let consulta = Arc::new(consulta);

    let nseg = (n_max + SEG - 1) / SEG; // segmento s cubre [1 + s*SEG, (s+1)*SEG] ∩ [1,N]
    let siguiente = Arc::new(AtomicU64::new(0));
    let total = Arc::new(Mutex::new(Acum::default()));
    let mut hs = Vec::new();
    for _ in 0..2 {
        let (primos, consulta, siguiente, total, mu) =
            (primos.clone(), consulta.clone(), siguiente.clone(), total.clone(), mu.clone());
        hs.push(thread::spawn(move || {
            let mut loc = Acum::default();
            let mut rem = vec![0u32; SEG as usize];
            let mut sig = vec![0u64; SEG as usize];
            loop {
                let s = siguiente.fetch_add(1, Ordering::SeqCst);
                if s >= nseg {
                    break;
                }
                let lo = 1 + s * SEG;
                let hi = std::cmp::min((s + 1) * SEG, n_max); // inclusive
                let len = (hi - lo + 1) as usize;
                for i in 0..len {
                    rem[i] = (lo + i as u64) as u32;
                    sig[i] = 1;
                }
                for &p in primos.iter() {
                    let p = p as u64;
                    if p * p > hi {
                        break;
                    }
                    let mut m = ((lo + p - 1) / p) * p;
                    while m <= hi {
                        let i = (m - lo) as usize;
                        let mut x = rem[i] as u64;
                        let mut pot = 1u64;
                        let mut suma = 1u64;
                        while x % p == 0 {
                            x /= p;
                            pot *= p;
                            suma += pot;
                        }
                        rem[i] = x as u32;
                        sig[i] *= suma;
                        m += p;
                    }
                }
                for i in 0..len {
                    let n = lo + i as u64;
                    let mut sg = sig[i];
                    if rem[i] > 1 && mu != "M4" {
                        sg *= rem[i] as u64 + 1;
                    }
                    if mu == "M2" {
                        sg -= n;
                    }
                    if mu == "M3" && i == 0 && s > 0 {
                        sg -= 1;
                    }
                    loc.suma += sg as u128;
                    if n >= desde {
                        let nf = n as f64;
                        let llg = nf.ln().ln();
                        let d = sg as f64 - eg * nf * llg;
                        let margen = eps * sg as f64;
                        if d > margen {
                            loc.viol += 1;
                            if loc.viol_lista.len() < 2000 {
                                loc.viol_lista.push((n, sg));
                            }
                        } else if d >= -margen {
                            loc.dudosos.push((n, sg));
                        }
                        if n > 5040 || desde > 5040 {
                            let ratio = sg as f64 / (nf * llg);
                            if ratio > loc.max_ratio || (ratio == loc.max_ratio && n < loc.max_n) {
                                loc.max_ratio = ratio;
                                loc.max_n = n;
                            }
                        }
                    }
                    if !consulta.is_empty() && consulta.binary_search(&n).is_ok() {
                        loc.consulta.push((n, sg));
                    }
                }
            }
            let mut t = total.lock().unwrap();
            t.suma += loc.suma;
            t.viol += loc.viol;
            t.viol_lista.extend(loc.viol_lista);
            t.dudosos.extend(loc.dudosos);
            t.consulta.extend(loc.consulta);
            if loc.max_ratio > t.max_ratio || (loc.max_ratio == t.max_ratio && loc.max_n < t.max_n) {
                t.max_ratio = loc.max_ratio;
                t.max_n = loc.max_n;
            }
        }));
    }
    for h in hs {
        h.join().unwrap();
    }
    let mut t = total.lock().unwrap();
    t.viol_lista.sort();
    t.dudosos.sort();
    t.consulta.sort();
    let lista = |v: &Vec<(u64, u64)>| {
        v.iter().map(|(n, s)| format!("[{},{}]", n, s)).collect::<Vec<_>>().join(",")
    };
    let json = format!(
        "{{\"N\":{},\"desde\":{},\"epsilon\":{:e},\"mutante\":\"{}\",\"suma_sigma\":\"{}\",\"max_ratio\":{:.17e},\"max_n\":{},\"n_violaciones\":{},\"violaciones\":[{}],\"dudosos\":[{}]}}",
        n_max, desde, eps, mu, t.suma, t.max_ratio, t.max_n, t.viol, lista(&t.viol_lista), lista(&t.dudosos)
    );
    fs::write(&salida, json).unwrap();
    let tsv: String = t.consulta.iter().map(|(n, s)| format!("{}\t{}\n", n, s)).collect();
    fs::write(format!("{}.consulta.tsv", salida), tsv).unwrap();
}
