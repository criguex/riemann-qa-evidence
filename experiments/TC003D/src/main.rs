//! TC003D: motor propio de Riemann–Siegel para Z(t). Solo la biblioteca estándar de Rust.
//! No usa FLINT, Arb, MPFR ni mpmath. Registro previo: prereg/TC003D-motor-hasta-el-cero-un-millon.md.
//! Copia de experiments/TC003B/src/main.rs con tres cambios: tabla de 400 términos (t hasta ~10⁶),
//! ceros en [t0, t1) y los mutantes c4-constante y fase-f64.
//!
//! Uso:
//!   tc003d-motor autoprueba
//!   tc003d-motor ceros <t0> <t1> [--mutante M]          ceros en [t0, t1) -> stdout; resumen JSON -> stderr
//!   tc003d-motor z [--mutante M] [--terminos K] t...    Z(t) (si no hay t, los lee de stdin)
//! Mutantes: ninguno, sin-c1, sin-correccion, theta-signo, f32-suma, n-menos-1 (TC003B),
//! c4-constante y fase-f64 (TC003D).

use std::env;
use std::io::{self, BufRead, BufWriter, Write};
use std::time::Instant;

// ---------------------------------------------------------------------------
// Doble-doble (pares de f64, ~32 cifras). Algoritmos de Dekker (1971) y Knuth:
// two_sum, two_prod con partición de Veltkamp (sin FMA, para no depender del hardware).
// ---------------------------------------------------------------------------

#[derive(Clone, Copy, Debug)]
struct DD {
    hi: f64,
    lo: f64,
}

#[inline]
fn two_sum(a: f64, b: f64) -> (f64, f64) {
    let s = a + b;
    let bb = s - a;
    (s, (a - (s - bb)) + (b - bb))
}

#[inline]
fn quick_two_sum(a: f64, b: f64) -> (f64, f64) {
    let s = a + b;
    (s, b - (s - a))
}

const SPLITTER: f64 = 134217729.0; // 2^27 + 1 (partición de Veltkamp para f64 de 53 bits)

#[inline]
fn split(a: f64) -> (f64, f64) {
    let t = SPLITTER * a;
    let hi = t - (t - a);
    (hi, a - hi)
}

#[inline]
fn two_prod(a: f64, b: f64) -> (f64, f64) {
    let p = a * b;
    let (ah, al) = split(a);
    let (bh, bl) = split(b);
    (p, ((ah * bh - p) + ah * bl + al * bh) + al * bl)
}

impl DD {
    fn from(x: f64) -> DD {
        DD { hi: x, lo: 0.0 }
    }
    fn add(self, b: DD) -> DD {
        let (s, e) = two_sum(self.hi, b.hi);
        let (t, f) = two_sum(self.lo, b.lo);
        let e = e + t;
        let (s, e) = quick_two_sum(s, e);
        let e = e + f;
        let (hi, lo) = quick_two_sum(s, e);
        DD { hi, lo }
    }
    fn neg(self) -> DD {
        DD { hi: -self.hi, lo: -self.lo }
    }
    fn sub(self, b: DD) -> DD {
        self.add(b.neg())
    }
    fn mul(self, b: DD) -> DD {
        let (p, e) = two_prod(self.hi, b.hi);
        let e = e + (self.hi * b.lo + self.lo * b.hi);
        let (hi, lo) = quick_two_sum(p, e);
        DD { hi, lo }
    }
    fn mul_f(self, b: f64) -> DD {
        let (p, e) = two_prod(self.hi, b);
        let e = e + self.lo * b;
        let (hi, lo) = quick_two_sum(p, e);
        DD { hi, lo }
    }
    fn div(self, b: DD) -> DD {
        let q1 = self.hi / b.hi;
        let r = self.sub(b.mul_f(q1));
        let q2 = r.hi / b.hi;
        let r = r.sub(b.mul_f(q2));
        let q3 = r.hi / b.hi;
        let (hi, lo) = quick_two_sum(q1, q2);
        DD { hi, lo }.add(DD::from(q3))
    }
    fn div_f(self, b: f64) -> DD {
        self.div(DD::from(b))
    }
    /// Multiplica por 2^k (exacto).
    fn scale2(self, k: i32) -> DD {
        let f = 2f64.powi(k);
        DD { hi: self.hi * f, lo: self.lo * f }
    }
    fn to_f64(self) -> f64 {
        self.hi + self.lo
    }
}

/// Suma una lista de términos del más chico al más grande (menos error de redondeo).
fn suma_inversa(terminos: &[DD]) -> DD {
    let mut s = DD::from(0.0);
    for t in terminos.iter().rev() {
        s = s.add(*t);
    }
    s
}

/// atan(x) = Σ (−1)^k x^(2k+1)/(2k+1), para |x| pequeño.
fn atan_dd(x: DD) -> DD {
    let x2 = x.mul(x);
    let mut p = x;
    let mut terminos = Vec::new();
    for k in 0..400 {
        let t = p.div_f((2 * k + 1) as f64);
        if k > 0 && t.hi.abs() < 1e-40 {
            break;
        }
        terminos.push(if k % 2 == 0 { t } else { t.neg() });
        p = p.mul(x2);
    }
    suma_inversa(&terminos)
}

/// atanh(x) = Σ x^(2k+1)/(2k+1), para |x| pequeño.
fn atanh_dd(x: DD) -> DD {
    let x2 = x.mul(x);
    let mut p = x;
    let mut terminos = Vec::new();
    for k in 0..400 {
        let t = p.div_f((2 * k + 1) as f64);
        if k > 0 && t.hi.abs() < 1e-40 {
            break;
        }
        terminos.push(t);
        p = p.mul(x2);
    }
    suma_inversa(&terminos)
}

// ---------------------------------------------------------------------------
// Racionales exactos (i128) para los números de Bernoulli de θ(t).
// ---------------------------------------------------------------------------

#[derive(Clone, Copy, Debug)]
struct Q {
    n: i128,
    d: i128,
}

fn gcd(a: i128, b: i128) -> i128 {
    if b == 0 {
        a.abs()
    } else {
        gcd(b, a % b)
    }
}

impl Q {
    fn new(n: i128, d: i128) -> Q {
        let g = gcd(n, d).max(1);
        let s = if d < 0 { -1 } else { 1 };
        Q { n: s * n / g, d: s * d / g }
    }
    fn add(self, o: Q) -> Q {
        Q::new(self.n * o.d + o.n * self.d, self.d * o.d)
    }
    fn mul(self, o: Q) -> Q {
        Q::new(self.n * o.n, self.d * o.d)
    }
}

fn binom(n: i128, k: i128) -> i128 {
    let mut r = 1i128;
    for i in 0..k {
        r = r * (n - i) / (i + 1);
    }
    r
}

/// B_0..B_m con Σ_{j=0}^{m} C(m+1, j) B_j = 0 (convención B_1 = −1/2).
fn bernoulli(m_max: usize) -> Vec<Q> {
    let mut b = vec![Q::new(1, 1)];
    for m in 1..=m_max {
        let mut s = Q::new(0, 1);
        for (j, bj) in b.iter().enumerate().take(m) {
            s = s.add(Q::new(binom(m as i128 + 1, j as i128), 1).mul(*bj));
        }
        b.push(s.mul(Q::new(-1, m as i128 + 1)));
    }
    b
}

/// Coeficientes de θ(t) ~ ... + Σ_k c_k / t^(2k−1), c_k = (1 − 2^(1−2k)) |B_2k| / (4k(2k−1)).
fn coef_theta(kmax: usize) -> Vec<Q> {
    let b = bernoulli(2 * kmax);
    (1..=kmax)
        .map(|k| {
            let p = 1i128 << (2 * k - 1);
            let bk = b[2 * k];
            let abs_b = Q::new(bk.n.abs(), bk.d);
            Q::new(p - 1, p).mul(abs_b).mul(Q::new(1, (4 * k * (2 * k - 1)) as i128))
        })
        .collect()
}

// ---------------------------------------------------------------------------
// Complejos mínimos, para la serie de Taylor de Ψ por la integral de Cauchy.
// ---------------------------------------------------------------------------

#[derive(Clone, Copy)]
struct C {
    re: f64,
    im: f64,
}

impl C {
    fn mul(self, o: C) -> C {
        C { re: self.re * o.re - self.im * o.im, im: self.re * o.im + self.im * o.re }
    }
    fn div(self, o: C) -> C {
        let den = o.re * o.re + o.im * o.im;
        C {
            re: (self.re * o.re + self.im * o.im) / den,
            im: (self.im * o.re - self.re * o.im) / den,
        }
    }
    fn cos(self) -> C {
        C { re: self.re.cos() * self.im.cosh(), im: -self.re.sin() * self.im.sinh() }
    }
}

const PI64: f64 = std::f64::consts::PI;

/// f(x) = Ψ(1/2 + x) = −cos(2πx² − 5π/8) / cos(2πx)  (x complejo).
fn psi_centrada(x: C) -> C {
    let x2 = x.mul(x);
    let num = C { re: 2.0 * PI64 * x2.re - 5.0 * PI64 / 8.0, im: 2.0 * PI64 * x2.im }.cos();
    let den = C { re: 2.0 * PI64 * x.re, im: 2.0 * PI64 * x.im }.cos();
    let q = num.div(den);
    C { re: -q.re, im: -q.im }
}

/// Ψ(p) = cos(2π(p² − p − 1/16)) / cos(2πp), fórmula directa (solo para la autoprueba).
fn psi_directa(p: f64) -> f64 {
    (2.0 * PI64 * (p * p - p - 1.0 / 16.0)).cos() / (2.0 * PI64 * p).cos()
}

const N_TAYLOR: usize = 100; // coeficientes de la serie de Ψ alrededor de p = 1/2
const M_CAUCHY: usize = 256; // puntos en el círculo |x| = 1

/// Coeficientes a_k de Ψ(1/2 + x) = Σ a_k x^k, por la fórmula de Cauchy discretizada en |x| = 1.
fn taylor_psi() -> (Vec<f64>, f64) {
    let mut a = vec![0.0; N_TAYLOR];
    let mut max_f: f64 = 0.0;
    for j in 0..M_CAUCHY {
        let phi = 2.0 * PI64 * (j as f64) / (M_CAUCHY as f64);
        let x = C { re: phi.cos(), im: phi.sin() };
        let fx = psi_centrada(x);
        max_f = max_f.max((fx.re * fx.re + fx.im * fx.im).sqrt());
        for (k, ak) in a.iter_mut().enumerate() {
            let ang = -2.0 * PI64 * (((k * j) % M_CAUCHY) as f64) / (M_CAUCHY as f64);
            *ak += fx.mul(C { re: ang.cos(), im: ang.sin() }).re;
        }
    }
    for (k, ak) in a.iter_mut().enumerate() {
        *ak /= M_CAUCHY as f64;
        if k % 2 == 1 {
            *ak = 0.0; // f es par en x
        }
    }
    (a, max_f)
}

/// Serie de Taylor de Ψ^(m)(1/2 + x): d_j = a_{j+m} (j+m)!/j!.
fn derivada(a: &[f64], m: usize) -> Vec<f64> {
    (0..a.len().saturating_sub(m))
        .map(|j| {
            let mut f = 1.0;
            for i in 1..=m {
                f *= (j + i) as f64;
            }
            a[j + m] * f
        })
        .collect()
}

fn combina(partes: &[(f64, Vec<f64>)]) -> Vec<f64> {
    let len = partes.iter().map(|(_, v)| v.len()).max().unwrap_or(0);
    let mut c = vec![0.0; len];
    for (coef, v) in partes {
        for (j, x) in v.iter().enumerate() {
            c[j] += coef * x;
        }
    }
    c
}

/// Series de Taylor (en x = p − 1/2) de C₀…C₄. `k12` es la constante del término Ψ⁽¹²⁾ de C₄
/// (2038431744 = 24·96⁴; el mutante c4-constante usa 5096079360).
fn coeficientes_rs(a: &[f64], k12: f64) -> Vec<Vec<f64>> {
    let pi2 = PI64 * PI64;
    let pi4 = pi2 * pi2;
    let pi6 = pi4 * pi2;
    let pi8 = pi4 * pi4;
    let d = |m: usize| derivada(a, m);
    vec![
        d(0),
        combina(&[(-1.0 / (96.0 * pi2), d(3))]),
        combina(&[(1.0 / (64.0 * pi2), d(2)), (1.0 / (18432.0 * pi4), d(6))]),
        combina(&[
            (-1.0 / (64.0 * pi2), d(1)),
            (-1.0 / (3840.0 * pi4), d(5)),
            (-1.0 / (5308416.0 * pi6), d(9)),
        ]),
        combina(&[
            (1.0 / (128.0 * pi2), d(0)),
            (19.0 / (24576.0 * pi4), d(4)),
            (11.0 / (5898240.0 * pi6), d(8)),
            (1.0 / (k12 * pi8), d(12)),
        ]),
    ]
}

fn horner(c: &[f64], x: f64) -> f64 {
    let mut s = 0.0;
    for v in c.iter().rev() {
        s = s * x + v;
    }
    s
}

// ---------------------------------------------------------------------------
// Motor
// ---------------------------------------------------------------------------

#[derive(Clone, Copy, PartialEq, Eq, Debug)]
enum Mut {
    Ninguno,
    SinC1,
    SinCorreccion,
    ThetaSigno,
    F32Suma,
    NMenos1,
    C4Constante,
    FaseF64,
}

impl Mut {
    fn parse(s: &str) -> Mut {
        match s {
            "ninguno" => Mut::Ninguno,
            "sin-c1" => Mut::SinC1,
            "sin-correccion" => Mut::SinCorreccion,
            "theta-signo" => Mut::ThetaSigno,
            "f32-suma" => Mut::F32Suma,
            "n-menos-1" => Mut::NMenos1,
            "c4-constante" => Mut::C4Constante,
            "fase-f64" => Mut::FaseF64,
            _ => panic!("mutante desconocido: {s}"),
        }
    }
    fn nombre(self) -> &'static str {
        match self {
            Mut::Ninguno => "ninguno",
            Mut::SinC1 => "sin-c1",
            Mut::SinCorreccion => "sin-correccion",
            Mut::ThetaSigno => "theta-signo",
            Mut::F32Suma => "f32-suma",
            Mut::NMenos1 => "n-menos-1",
            Mut::C4Constante => "c4-constante",
            Mut::FaseF64 => "fase-f64",
        }
    }
}

const N_TABLA: usize = 400; // ln n y n^(-1/2) para n < 400 (alcanza hasta t ≈ 9,9·10⁵)

struct Motor {
    pi: DD,
    two_pi: DD,
    ln2: DD,
    ln_n: Vec<DD>,
    inv_sqrt: Vec<f64>,
    ln_n32: Vec<f32>,
    inv_sqrt32: Vec<f32>,
    coef_t: Vec<f64>,
    coef_t_q: Vec<Q>,
    rs: Vec<Vec<f64>>,
    taylor_max_f: f64,
    mutante: Mut,
    terminos: usize, // usa C_0..C_terminos
    evals: u64,
}

impl Motor {
    fn new(mutante: Mut, terminos: usize) -> Motor {
        let uno = DD::from(1.0);
        let pi = atan_dd(uno.div_f(5.0)).scale2(4).sub(atan_dd(uno.div_f(239.0)).scale2(2)); // Machin
        let ln2 = atanh_dd(uno.div_f(3.0)).scale2(1); // ln 2 = 2 atanh(1/3)
        let mut m = Motor {
            pi,
            two_pi: pi.scale2(1),
            ln2,
            ln_n: vec![],
            inv_sqrt: vec![],
            ln_n32: vec![],
            inv_sqrt32: vec![],
            coef_t: vec![],
            coef_t_q: vec![],
            rs: vec![],
            taylor_max_f: 0.0,
            mutante,
            terminos,
            evals: 0,
        };
        m.ln_n = (0..N_TABLA)
            .map(|n| if n == 0 { DD::from(0.0) } else { m.ln_dd(DD::from(n as f64)) })
            .collect();
        m.inv_sqrt = (0..N_TABLA).map(|n| if n == 0 { 0.0 } else { 1.0 / (n as f64).sqrt() }).collect();
        m.ln_n32 = (0..N_TABLA).map(|n| if n == 0 { 0.0 } else { (n as f32).ln() }).collect();
        m.inv_sqrt32 = (0..N_TABLA).map(|n| if n == 0 { 0.0 } else { 1.0 / (n as f32).sqrt() }).collect();
        m.coef_t_q = coef_theta(5);
        m.coef_t = m.coef_t_q.iter().map(|q| q.n as f64 / q.d as f64).collect();
        let (a, max_f) = taylor_psi();
        let k12 = if mutante == Mut::C4Constante { 5096079360.0 } else { 2038431744.0 };
        m.rs = coeficientes_rs(&a, k12);
        m.taylor_max_f = max_f;
        m
    }

    /// ln(x) en doble-doble: x = 2^e m, ln x = e ln 2 + 2 atanh((m−1)/(m+1)).
    fn ln_dd(&self, x: DD) -> DD {
        let e = x.hi.log2().round() as i32;
        let m = x.scale2(-e);
        let uno = DD::from(1.0);
        let s = m.sub(uno).div(m.add(uno));
        self.ln2.mul_f(e as f64).add(atanh_dd(s).scale2(1))
    }

    /// θ(t) = (t/2) ln(t/2π) − t/2 − π/8 + Σ_{k=1}^{5} c_k / t^(2k−1).
    fn theta(&self, t: f64) -> DD {
        let u = DD::from(t).div(self.two_pi);
        let l = self.ln_dd(u);
        let mut th = l.mul_f(0.5 * t).sub(DD::from(0.5 * t)).sub(self.pi.scale2(-3));
        let inv = 1.0 / t;
        let inv2 = inv * inv;
        let mut pw = inv;
        let mut corr = 0.0;
        for c in &self.coef_t {
            corr += c * pw;
            pw *= inv2;
        }
        th = th.add(DD::from(corr));
        th
    }

    fn reduce(&self, x: DD) -> f64 {
        let k = (x.hi / self.two_pi.hi).round();
        x.sub(self.two_pi.mul_f(k)).to_f64()
    }

    fn resto(&self, a: f64, nn: usize, p: f64) -> f64 {
        if self.mutante == Mut::SinCorreccion {
            return 0.0;
        }
        let x = p - 0.5;
        let w = 1.0 / a; // (t/2π)^(-1/2)
        let mut s = 0.0;
        let mut wp = 1.0;
        for k in 0..=self.terminos {
            if !(k == 1 && self.mutante == Mut::SinC1) {
                s += horner(&self.rs[k], x) * wp;
            }
            wp *= w;
        }
        let signo = if (nn - 1) % 2 == 0 { 1.0 } else { -1.0 }; // (−1)^(N−1)
        signo * s / a.sqrt() // (t/2π)^(-1/4)
    }

    /// Z(t) por Riemann–Siegel.
    fn z(&mut self, t: f64) -> f64 {
        self.evals += 1;
        let a = (t / self.two_pi.hi).sqrt();
        let nn = a.floor() as usize;
        assert!(nn >= 2 && nn + 1 < N_TABLA, "t fuera del rango del motor: {t}");
        let p = a - nn as f64;
        let nsum = if self.mutante == Mut::NMenos1 { nn - 1 } else { nn };
        let th = self.theta(t);
        let principal = if self.mutante == Mut::F32Suma {
            let th32 = th.hi as f32;
            let t32 = t as f32;
            let mut s: f32 = 0.0;
            for n in 1..=nsum {
                s += self.inv_sqrt32[n] * (th32 - t32 * self.ln_n32[n]).cos();
            }
            2.0 * s as f64
        } else if self.mutante == Mut::FaseF64 {
            let th64 = th.hi;
            let dos_pi = self.two_pi.hi;
            let mut s = 0.0;
            for n in 1..=nsum {
                let x = th64 - t * self.ln_n[n].hi;
                let fase = x - (x / dos_pi).round() * dos_pi;
                s += self.inv_sqrt[n] * fase.cos();
            }
            2.0 * s
        } else {
            let th = if self.mutante == Mut::ThetaSigno { th.neg() } else { th };
            let mut s = 0.0;
            for n in 1..=nsum {
                let fase = self.reduce(th.sub(self.ln_n[n].mul_f(t)));
                s += self.inv_sqrt[n] * fase.cos();
            }
            2.0 * s
        };
        principal + self.resto(a, nn, p)
    }

    /// g_n: θ(g_n) = nπ, por Newton.
    fn gram(&self, n: i64, guess: f64) -> f64 {
        let obj = self.pi.mul_f(n as f64);
        let mut g = guess;
        for _ in 0..60 {
            let r = self.theta(g).sub(obj).to_f64();
            let d = 0.5 * (g / self.two_pi.hi).ln();
            let paso = r / d;
            g -= paso;
            if paso.abs() <= 1e-13 * g {
                break;
            }
        }
        g
    }
}

fn positivo(z: f64) -> bool {
    z >= 0.0
}

struct Incompleto {
    ga: f64,
    gb: f64,
    m: usize,
    hallados: usize,
}

struct Resultado {
    ceros: Vec<(f64, f64)>,
    bloques: usize,
    intervalos_gram: usize,
    max_sub: usize,
    refinados: usize,
    incompletos: Vec<Incompleto>,
    cambios_extra: usize,
}

const SUB_INICIAL: usize = 4;
const SUB_MAX: usize = 1024;

fn biseccion(m: &mut Motor, mut u: f64, mut zu: f64, mut v: f64) -> f64 {
    loop {
        let mid = 0.5 * (u + v);
        if mid <= u || mid >= v || v - u <= 2e-12 {
            break;
        }
        let zm = m.z(mid);
        if positivo(zm) == positivo(zu) {
            u = mid;
            zu = zm;
        } else {
            v = mid;
        }
    }
    0.5 * (u + v)
}

fn buscar_ceros(m: &mut Motor, t0: f64, t1: f64) -> Resultado {
    let pi = m.pi.hi;
    let mut n_lo = (m.theta(t0).hi / pi).floor() as i64 - 1;
    let n_hi = (m.theta(t1).hi / pi).ceil() as i64 + 1;
    // (n, g_n, Z(g_n))
    let mut gram: Vec<(i64, f64, f64)> = Vec::new();
    let mut guess = t0;
    for n in n_lo..=n_hi {
        let g = m.gram(n, guess);
        let zg = m.z(g);
        gram.push((n, g, zg));
        guess = g + pi / (0.5 * (g / m.two_pi.hi).ln());
    }
    let bueno = |n: i64, z: f64| if n % 2 == 0 { z > 0.0 } else { z < 0.0 };
    // extender hacia abajo hasta tener un punto bueno <= t0
    while !gram.iter().any(|&(n, g, z)| g <= t0 && bueno(n, z)) {
        n_lo -= 1;
        let g0 = gram[0].1;
        let g = m.gram(n_lo, g0 - pi / (0.5 * (g0 / m.two_pi.hi).ln()));
        let zg = m.z(g);
        gram.insert(0, (n_lo, g, zg));
    }
    // extender hacia arriba hasta tener un punto bueno >= t1
    while !gram.iter().any(|&(n, g, z)| g >= t1 && bueno(n, z)) {
        let &(n, g0, _) = gram.last().unwrap();
        let g = m.gram(n + 1, g0 + pi / (0.5 * (g0 / m.two_pi.hi).ln()));
        let zg = m.z(g);
        gram.push((n + 1, g, zg));
    }
    let buenos: Vec<usize> = (0..gram.len()).filter(|&i| bueno(gram[i].0, gram[i].2)).collect();
    let i_ini = *buenos.iter().filter(|&&i| gram[i].1 <= t0).last().unwrap();
    let i_fin = *buenos.iter().find(|&&i| gram[i].1 >= t1).unwrap();
    let buenos: Vec<usize> = buenos.into_iter().filter(|&i| i >= i_ini && i <= i_fin).collect();

    let mut res = Resultado {
        ceros: vec![],
        bloques: 0,
        intervalos_gram: 0,
        max_sub: SUB_INICIAL,
        refinados: 0,
        incompletos: vec![],
        cambios_extra: 0,
    };
    for par in buenos.windows(2) {
        let (ia, ib) = (par[0], par[1]);
        let mbloque = ib - ia;
        res.bloques += 1;
        res.intervalos_gram += mbloque;
        // malla inicial: puntos de Gram + SUB_INICIAL subpasos por intervalo
        let mut pts: Vec<(f64, f64)> = Vec::new();
        for i in ia..ib {
            let (ga, gb) = (gram[i].1, gram[i + 1].1);
            pts.push((ga, gram[i].2));
            for s in 1..SUB_INICIAL {
                let t = ga + (gb - ga) * (s as f64) / (SUB_INICIAL as f64);
                let zt = m.z(t);
                pts.push((t, zt));
            }
        }
        pts.push((gram[ib].1, gram[ib].2));
        let mut sub = SUB_INICIAL;
        let cuenta = |pts: &Vec<(f64, f64)>| pts.windows(2).filter(|w| positivo(w[0].1) != positivo(w[1].1)).count();
        let mut c = cuenta(&pts);
        while c < mbloque && sub < SUB_MAX {
            let mut nuevos = Vec::with_capacity(pts.len() * 2);
            for w in pts.windows(2) {
                nuevos.push(w[0]);
                let t = 0.5 * (w[0].0 + w[1].0);
                let zt = m.z(t);
                nuevos.push((t, zt));
            }
            nuevos.push(*pts.last().unwrap());
            pts = nuevos;
            sub *= 2;
            c = cuenta(&pts);
        }
        if sub > SUB_INICIAL {
            res.refinados += 1;
        }
        res.max_sub = res.max_sub.max(sub);
        if c < mbloque {
            res.incompletos.push(Incompleto { ga: gram[ia].1, gb: gram[ib].1, m: mbloque, hallados: c });
        }
        if c > mbloque {
            res.cambios_extra += c - mbloque;
        }
        for w in pts.windows(2) {
            if positivo(w[0].1) != positivo(w[1].1) {
                let g = biseccion(m, w[0].0, w[0].1, w[1].0);
                if g >= t0 && g < t1 {
                    let h = 1e-6;
                    let pend = (m.z(g + h) - m.z(g - h)) / (2.0 * h);
                    res.ceros.push((g, pend));
                }
            }
        }
    }
    res
}

// ---------------------------------------------------------------------------
// Autoprueba
// ---------------------------------------------------------------------------

struct Autoprueba {
    pi_hi_igual: bool,
    pi_lo_dif: f64,
    ln6_dif: f64,
    psi_max_dif: f64,
    taylor_max_f: f64,
}

impl Autoprueba {
    fn pasa(&self) -> bool {
        self.pi_hi_igual && self.pi_lo_dif <= 1e-31 && self.ln6_dif <= 1e-30 && self.psi_max_dif <= 1e-13
    }
    fn json(&self, m: &Motor) -> String {
        let fr: Vec<String> = m.coef_t_q.iter().map(|q| format!("\"{}/{}\"", q.n, q.d)).collect();
        format!(
            "{{\"pi_hi_igual_a_f64_PI\": {}, \"pi_lo_menos_sin_PI\": {:e}, \"ln6_menos_ln2_ln3\": {:e}, \"psi_serie_vs_directa_max\": {:e}, \"max_abs_psi_en_circulo\": {:e}, \"coef_theta\": [{}], \"pasa\": {}}}",
            self.pi_hi_igual,
            self.pi_lo_dif,
            self.ln6_dif,
            self.psi_max_dif,
            self.taylor_max_f,
            fr.join(", "),
            self.pasa()
        )
    }
}

fn autoprueba(m: &Motor) -> Autoprueba {
    let pi_hi_igual = m.pi.hi == PI64;
    let pi_lo_dif = (m.pi.lo - PI64.sin()).abs();
    let ln6 = m.ln_dd(DD::from(6.0));
    let ln6_dif = ln6.sub(m.ln_n[2].add(m.ln_n[3])).to_f64().abs();
    let mut psi_max_dif: f64 = 0.0;
    for i in 0..=20 {
        if i == 5 || i == 15 {
            continue; // p = 1/4 y 3/4: la fórmula directa divide por ~0
        }
        let p = i as f64 / 20.0;
        let serie = horner(&m.rs[0], p - 0.5);
        psi_max_dif = psi_max_dif.max((serie - psi_directa(p)).abs());
    }
    Autoprueba { pi_hi_igual, pi_lo_dif, ln6_dif, psi_max_dif, taylor_max_f: m.taylor_max_f }
}

// ---------------------------------------------------------------------------

fn opcion(args: &mut Vec<String>, nombre: &str) -> Option<String> {
    let i = args.iter().position(|a| a == nombre)?;
    let v = args.get(i + 1).cloned();
    args.drain(i..(i + 2).min(args.len()));
    v
}

fn main() {
    let mut args: Vec<String> = env::args().skip(1).collect();
    let mutante = Mut::parse(&opcion(&mut args, "--mutante").unwrap_or_else(|| "ninguno".into()));
    let terminos: usize = opcion(&mut args, "--terminos").map(|s| s.parse().unwrap()).unwrap_or(4);
    assert!(terminos <= 4);
    let modo = args.first().cloned().unwrap_or_default();
    let mut m = Motor::new(mutante, terminos);
    let ap = autoprueba(&m);
    let stdout = io::stdout();
    let mut out = BufWriter::new(stdout.lock());
    match modo.as_str() {
        "autoprueba" => {
            writeln!(out, "{}", ap.json(&m)).unwrap();
        }
        "z" => {
            let mut ts: Vec<String> = args[1..].to_vec();
            if ts.is_empty() {
                for l in io::stdin().lock().lines() {
                    let l = l.unwrap();
                    if !l.trim().is_empty() {
                        ts.push(l.trim().to_string());
                    }
                }
            }
            for s in ts {
                let t: f64 = s.parse().unwrap();
                let zt = m.z(t);
                writeln!(out, "{} {:.17e}", s, zt).unwrap();
            }
        }
        "ceros" => {
            let t0: f64 = args[1].parse().unwrap();
            let t1: f64 = args[2].parse().unwrap();
            let inicio = Instant::now();
            let r = buscar_ceros(&mut m, t0, t1);
            for (j, (g, pend)) in r.ceros.iter().enumerate() {
                writeln!(out, "{} {:.12} {:.2e}", j + 1, g, pend).unwrap();
            }
            let inc: Vec<String> = r
                .incompletos
                .iter()
                .take(50)
                .map(|b| format!("[{:.6}, {:.6}, {}, {}]", b.ga, b.gb, b.m, b.hallados))
                .collect();
            eprintln!(
                "{{\"mutante\": \"{}\", \"t0\": {}, \"t1\": {}, \"ceros\": {}, \"bloques\": {}, \"intervalos_gram\": {}, \"bloques_refinados\": {}, \"max_subpasos\": {}, \"bloques_incompletos\": {}, \"incompletos_primeros\": [{}], \"cambios_de_mas\": {}, \"evaluaciones_z\": {}, \"segundos\": {:.2}, \"autoprueba\": {}}}",
                mutante.nombre(),
                t0,
                t1,
                r.ceros.len(),
                r.bloques,
                r.intervalos_gram,
                r.refinados,
                r.max_sub,
                r.incompletos.len(),
                inc.join(", "),
                r.cambios_extra,
                m.evals,
                inicio.elapsed().as_secs_f64(),
                ap.json(&m)
            );
        }
        _ => {
            eprintln!("uso: tc003d-motor autoprueba | ceros <t0> <t1> | z t... [--mutante M] [--terminos K]");
            std::process::exit(64);
        }
    }
}
