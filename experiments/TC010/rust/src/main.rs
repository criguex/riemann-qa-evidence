use std::sync::atomic::{AtomicU64, Ordering};
use std::sync::Mutex;

#[inline]
fn powmod(mut b: u64, mut e: u64, n: u64) -> u64 {
    let mut r = 1u64;
    b %= n;
    while e > 0 {
        if e & 1 == 1 { r = r * b % n; }
        b = b * b % n;
        e >>= 1;
    }
    r
}

/// true si a es testigo fuerte de que n (impar > 2) es compuesto
#[inline]
fn es_testigo(a: u64, n: u64, d: u64, s: u32) -> bool {
    let mut x = powmod(a, d, n);
    if x == 1 || x == n - 1 { return false; }
    for _ in 1..s {
        x = x * x % n;
        if x == n - 1 { return false; }
    }
    true
}

fn menor_testigo(n: u64) -> u64 {
    let mut d = n - 1;
    let mut s = 0;
    while d % 2 == 0 { d /= 2; s += 1; }
    let mut a = 2u64;
    loop {
        if es_testigo(a, n, d, s) { return a; }
        a += 1;
        assert!(a < n, "sin testigo para {}", n);
    }
}

struct Acum {
    hist: Vec<u64>,
    primos_impares: u64,
    compuestos_impares: u64,
    ge3: Vec<(u64, u64)>,
    max_w: u64,
    max_w_n: u64,
    max_ratio: f64,
    max_ratio_n: u64,
    max_ratio_w: u64,
    viol: u64,
    primera_viol: u64,
}

fn main() {
    let args: Vec<String> = std::env::args().collect();
    let limite: u64 = args[1].parse().unwrap(); // se barre n impar, 3 <= n < limite
    let hilos: usize = args[2].parse().unwrap();
    let raiz = (limite as f64).sqrt() as u64 + 2;
    let mut pequenos = vec![true; raiz as usize + 1];
    let mut ps: Vec<u64> = vec![];
    for i in 2..=raiz as usize {
        if pequenos[i] {
            if i > 2 { ps.push(i as u64); }
            let mut j = i * i;
            while j <= raiz as usize { pequenos[j] = false; j += i; }
        }
    }
    const BLOQ: u64 = 1 << 22; // impares por bloque
    let total_impares = (limite - 3 + 1) / 2 + 1;
    let nbloques = (total_impares + BLOQ - 1) / BLOQ;
    let sig = AtomicU64::new(0);
    let global = Mutex::new(Acum { hist: vec![0; 4096], primos_impares: 0, compuestos_impares: 0, ge3: vec![], max_w: 0, max_w_n: 0, max_ratio: 0.0, max_ratio_n: 0, max_ratio_w: 0, viol: 0, primera_viol: 0 });
    std::thread::scope(|sc| {
        for _ in 0..hilos {
            sc.spawn(|| {
                let mut loc = Acum { hist: vec![0; 4096], primos_impares: 0, compuestos_impares: 0, ge3: vec![], max_w: 0, max_w_n: 0, max_ratio: 0.0, max_ratio_n: 0, max_ratio_w: 0, viol: 0, primera_viol: 0 };
                loop {
                    let b = sig.fetch_add(1, Ordering::SeqCst);
                    if b >= nbloques { break; }
                    let i0 = b * BLOQ; // n = 3 + 2*i
                    let i1 = ((b + 1) * BLOQ).min(total_impares);
                    let lo = 3 + 2 * i0;
                    let mut compuesto = vec![false; (i1 - i0) as usize];
                    for &p in &ps {
                        let mut m = p * p;
                        if m < lo {
                            m = ((lo + p - 1) / p) * p;
                            if m % 2 == 0 { m += p; }
                        }
                        while m < 3 + 2 * i1 {
                            if m >= lo { compuesto[((m - 3) / 2 - i0) as usize] = true; }
                            m += 2 * p;
                        }
                    }
                    for k in 0..(i1 - i0) {
                        let n = 3 + 2 * (i0 + k);
                        if n >= limite { break; }
                        if !compuesto[k as usize] { loc.primos_impares += 1; continue; }
                        loc.compuestos_impares += 1;
                        let w = menor_testigo(n);
                        loc.hist[(w as usize).min(4095)] += 1;
                        if w >= 3 { loc.ge3.push((n, w)); }
                        if w > loc.max_w || (w == loc.max_w && n < loc.max_w_n) { loc.max_w = w; loc.max_w_n = n; }
                        let ln = (n as f64).ln();
                        let cota = 2.0 * ln * ln;
                        let r = w as f64 / cota;
                        if r > loc.max_ratio { loc.max_ratio = r; loc.max_ratio_n = n; loc.max_ratio_w = w; }
                        if (w as f64) > cota { loc.viol += 1; if loc.primera_viol == 0 || n < loc.primera_viol { loc.primera_viol = n; } }
                    }
                }
                let mut g = global.lock().unwrap();
                for i in 0..4096 { g.hist[i] += loc.hist[i]; }
                g.primos_impares += loc.primos_impares;
                g.compuestos_impares += loc.compuestos_impares;
                g.ge3.extend(loc.ge3);
                if loc.max_w > g.max_w || (loc.max_w == g.max_w && loc.max_w_n < g.max_w_n) { g.max_w = loc.max_w; g.max_w_n = loc.max_w_n; }
                if loc.max_ratio > g.max_ratio { g.max_ratio = loc.max_ratio; g.max_ratio_n = loc.max_ratio_n; g.max_ratio_w = loc.max_ratio_w; }
                g.viol += loc.viol;
                if loc.primera_viol != 0 && (g.primera_viol == 0 || loc.primera_viol < g.primera_viol) { g.primera_viol = loc.primera_viol; }
            });
        }
    });
    let mut g = global.into_inner().unwrap();
    g.ge3.sort();
    println!("limite={} (impares 3 <= n < limite)", limite);
    println!("primos_impares={}", g.primos_impares);
    println!("compuestos_impares={}", g.compuestos_impares);
    println!("max_menor_testigo={} primer_n={}", g.max_w, g.max_w_n);
    println!("max_cociente_a_sobre_2ln2n={:.6} n={} a={}", g.max_ratio, g.max_ratio_n, g.max_ratio_w);
    println!("violaciones_cota_de_bach={} primera={}", g.viol, g.primera_viol);
    for (w, c) in g.hist.iter().enumerate() { if *c > 0 { println!("hist a={} n={}", w, c); } }
    if args.len() > 3 {
        let mut s = String::new();
        for (n, w) in &g.ge3 { s.push_str(&format!("{}\t{}\n", n, w)); }
        std::fs::write(&args[3], s).unwrap();
    }
}
