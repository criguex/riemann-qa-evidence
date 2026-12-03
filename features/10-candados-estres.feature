# language: es
# Registro previo: prereg/TC024-estres-de-candados.md (commit 64459fd); prereg/TC024-b-repeticion-h3-y-h4.md (commit b88e698, escrito después de ver TC024); prereg/TC024-c-raiz-sin-redondeo.md (commit dd8ac36, escrito después de ver TC024-b); prereg/TC024-d-candado-corregido.md (commit 2a273bc, con la página corregida, después de dos corridas de humo)
# Resultados: experiments/TC024/RESULTADOS.md
# Evidencia: evidence/TC024/ (H1, H2, C-VER; corrida con código 1), evidence/TC024-b/ (H3), evidence/TC024-c/ (H4 y veredictos finales), evidence/TC024-d/ (H4 contra la página corregida)
# FINDINGS.md (F17, F18): TC024 se cayó en H3 y en H4 por dos errores míos; TC024-b y TC024-c los repitieron con copias de una línea.
# Fuera del plan externo: pone a prueba la estación 6 del sitio (site/candados.html). Solo semiprimos generados aquí; ninguna llave real.

@HU-CANDADOS @TC024 @guerra
Característica: Un candado RSA no se abre sin conocer p y q, y uno mal hecho sí
  Como visitante de la estación 6 que quiere saber por qué el candado aguanta
  Quiero medir cuánto cuesta multiplicar, cuánto cuesta des-multiplicar y qué candados mal hechos se abren
  Para que lo que dice la página salga de datos medidos y no de memoria

  Antecedentes:
    Dado guerra con WSL2 Ubuntu 24.04, Python 3.12.3, python-flint 0.9.0 (FLINT 3.6.0) y gmpy2 2.3.2
    Y un generador SHAKE-256 con semilla fija, que no es un generador de llaves real
    Y cada factor hallado se comprueba multiplicando de vuelta y con el test de primalidad de FLINT

  @CA-TC024.1 @cumple
  Escenario: Multiplicar dos primos tarda menos de un milisegundo
    Cuando multiplico p × q con p y q de 16 a 2048 bits, con int de Python y con gmpy2
    Entonces la mediana de cada caso es menor que 1 ms
    Y el mismo cronómetro ve más de 1 ms en la tentativa sobre un semiprimo de 40 bits
    Pero esto no dice nada de lo que cuesta volver atrás
    # Medido: máximo 3,69 µs (p y q de 2048 bits); con 1024 bits, 1,03 µs (int) y 0,185 µs (gmpy2). Control: 20,7 ms

  @CA-TC024.2 @cumple
  Esquema del escenario: Des-multiplicar crece como dice la teoría de cada método
    Dado semiprimos balanceados de 20 bits en adelante, 3 por tamaño
    Cuando los factorizo con "<método>" hasta que un intento pasa de "<tope>"
    Entonces el ajuste "<forma>" da "<predicción>"
    Y los datos crudos quedan en "evidence/TC024/h2_<archivo>.tsv"
    Pero la máquina es compartida y los tres métodos corren a la vez

    Ejemplos:
      | método                    | tope  | forma                          | predicción                                  | archivo   |
      | división por tentativa    | 60 s  | log₂ t = a + b·bits            | b entre 0,40 y 0,60; último tamaño 56 a 64   | tentativa |
      | Pollard ρ (Brent)         | 120 s | log₂ t = a + b·bits            | b entre 0,20 y 0,33; último tamaño 100 a 124 | rho       |
      | FLINT fmpz.factor (criba) | 300 s | ln t = a + c·√(ln n · ln ln n)  | c entre 0,6 y 1,4; último tamaño 230 a 290   | flint     |
    # Medido: tentativa b = 0,499, último 60 bits (24,0 s); ρ b = 0,248, último 108 bits (44,9 s); FLINT c = 0,843, último 250 bits (141 s)

  @CA-TC024.3 @cumple
  Escenario: Desde 56 bits, la biblioteca gana a ρ y ρ gana a la tentativa
    Cuando comparo las medianas de cada tamaño medido por varios métodos
    Entonces FLINT es más rápido que ρ y ρ más rápido que la tentativa
    # Medido: 0 violaciones (evidence/TC024-c/veredictos.json)

  @CA-TC024.4 @cumple
  Escenario: Extrapolado a 2048 bits, ningún método medido termina antes que la edad del universo
    Dado el ajuste de cada método
    Cuando lo extrapolo a 1024 y 2048 bits en un núcleo de guerra
    Entonces a 2048 bits los tres dan más de 1,38·10¹⁰ años
    Y a 1024 bits los tres dan más de 10⁶ años
    Pero es una EXTRAPOLACIÓN, no una medición; la criba del cuerpo de números (GNFS) y muchas máquinas bajan mucho el número
    # Extrapolado a 2048 bits: tentativa ~10^293 años, ρ ~10^139, FLINT ~10^21 (10^11 veces la edad del universo). A 1024 bits FLINT da ~5·10^8 años
    # Referencia GNFS (no medida): ~6,3·10^14 años-núcleo para 2048 bits; con un millón de núcleos, ~6,3·10^8 años

  @CA-TC024.5 @cumple
  Esquema del escenario: Los candados mal hechos de 2048 bits se abren de un golpe
    Dado el candado "<candado>" de 2048 bits
    Cuando lo ataco con Fermat, Pollard p − 1, tentativa hasta 2²⁴, ρ y FLINT, cada uno con su tope
    Entonces lo abre "<predicción>"
    Y la evidencia queda en "evidence/TC024-b/h3.json"

    Ejemplos:
      | candado                    | predicción                                                    |
      | M1 · p = q                 | Fermat en 1 iteración; FLINT en menos de 120 s                |
      | M2 · \|p − q\| ≈ 2⁵⁰⁰        | Fermat en 1 iteración                                         |
      | M3 · p − 1 liso            | Pollard p − 1 en 0,1 a 30 s                                    |
      | M4 · primo de 20 bits      | p − 1, tentativa y ρ; FLINT sin predicción                    |
    # Medido: M1 Fermat 128 µs y FLINT 2,32 s; M2 Fermat 197 µs; M3 p − 1 4,43 s; M4 ρ 3,34 ms, tentativa 189 ms, p − 1 3,33 s y FLINT 39,9 s
    # 29 de 29 celdas con predicción como se predijo (TC024-b; la corrida TC024 se cayó en M4 · ρ, FINDINGS F17)

  @CA-TC024.6 @cumple
  Escenario: Un candado bien hecho del mismo tamaño no se abre
    Dado un candado de 2048 bits con p y q de 1024 bits al azar
    Cuando lo ataco con los mismos cinco ataques y los mismos topes
    Entonces ninguno lo abre
    Pero no abrirlo dentro de un tope no prueba que no se pueda abrir
    # Medido: Fermat, p − 1 y tentativa terminaron sin factor; ρ (60 s) y FLINT (120 s) llegaron al tope

  @CA-TC024.7 @sobrevive
  Escenario: El guardián G1 de TC009 tiene un punto ciego con el primo chico
    Cuando reviso los cinco candados con G1 (|p − q| > 2^(nlen/2 − 100))
    Entonces rechaza M1 y M2 y deja pasar M3, M4 y el control
    Pero M3 y M4 sobreviven a G1 (predicho): G1 solo mira |p − q|; a M4 lo atraparía un control de tamaño de cada primo
    # Medido: 5 de 5 como se predijo

  @CA-TC024.8 @cumple
  Escenario: El candado de la página no falla con lo que la interfaz deja hacer
    Dado el JavaScript de "site/candados.html" corrido en Node con un DOM falso
    Cuando pruebo los 441 pares de los <select>, mensajes vacíos, largos, con eñes y con HTML, y el espía con sus dos candados
    Entonces no se cae, no se cuelga ni da un resultado falso
    Y la evidencia queda en "evidence/TC024-c/h4.json"
    # Medido: 420 pares ida y vuelta bien y 21 rechazados (p = q); sin inyección de HTML; el espía abre «cerca» en 1 paso y no «lejos»
    # Sin predicción: en 2 314 de 10 920 letras cerradas mᵉ < n (se abren con una raíz entera, sin llave), en 404 de los 420 pares

  @CA-TC024.9 @falla
  Esquema del escenario: Con entradas que la interfaz no permite, las funciones de la página fallan
    Cuando llamo "<función>" con "<entrada>"
    Entonces "<predicción>"
    Pero la interfaz no deja escribir esa entrada: es un fallo latente, no uno que vea el visitante

    Ejemplos:
      | función  | entrada                                     | predicción                       |
      | armar    | p = 0                                       | se cae (división entre cero)     |
      | armar    | p = 1                                       | se cuelga                        |
      | armar    | p = 15, q = 21 o p = 2, q = 3 o p = −7      | da un mensaje distinto sin aviso |
      | armar    | «abc», «», «7.5», «1e2»                      | se cae                           |
      | esPrimo  | 318665857834031151167461 y 3317044064679887385961981 | dice «primo» y son compuestos |
      | raiz     | n de 170 a 1024 bits                        | se cuelga                        |
      | raiz     | n de 2048 bits                              | se cae                           |
      | fermat   | n primo, 0, 1 o −15                         | dice que abrió con «primos» falsos |
    # Medido (TC024-c): las 27 entradas pasan como se predijo; son fallos latentes de la página, reportados en FINDINGS.md
    # La etiqueta @falla es de la página, no de la predicción: la predicción se cumplió
    # Corregido después en la página (rama sitio-mejoras): ver @CA-TC024.11

  @CA-TC024.10 @cumple
  Escenario: Cada factorización se verifica y el verificador ve los factores falsos
    Cuando multiplico de vuelta cada factor hallado y pruebo su primalidad con FLINT y gmpy2
    Entonces no hay ninguna discrepancia
    Y el verificador rechaza f + 2, 1, n, un primo que no divide y un compuesto que divide
    # Medido: 267 factorizaciones verificadas, 0 discrepancias; C-VER 6 de 6

  @CA-TC024.11 @TC024-d @cumple
  Esquema del escenario: Con la página corregida, las mismas entradas se rechazan con un aviso claro
    Dado el JavaScript corregido de "site/candados.html" corrido en Node con el mismo DOM falso
    Cuando llamo "<función>" con "<entrada>"
    Entonces "<resultado>"
    Pero la interfaz sigue igual: en los 441 pares de los <select> da lo mismo que la página de antes

    Ejemplos:
      | función  | entrada                                              | resultado                                           |
      | armar    | p = 0, 1, −7, 15 y 21, 2 y 3, «abc», «», «7.5», «1e2» | rechaza con aviso («p = 15 no es primo: 15 = 3 × 5.») |
      | esPrimo  | 318665857834031151167461                             | dice compuesto, como FLINT                          |
      | esPrimo  | 3317044064679887385961981, 2^127 − 1, 1024 bits      | «Este número es muy grande para esta página»        |
      | raiz     | n de 40 a 82 bits y 2 004 cuadrados k², k² ± 1       | exacta                                              |
      | raiz     | n de 100, 160, 1024 y 2048 bits                      | «muy grande para esta página»                       |
      | fermat   | n primo, 0, 1, −15, 4, 45, 256 y 2048 bits           | rechaza con aviso; no dice «¡Abierto!»              |
    # Medido (evidence/TC024-d/h4.json): 69 de 69 casos con predicción como se predijo, 1 sin predicción; 0 cuelga, 0 excepción, 0 falso
    # U2: 1 323 de 1 323 corridas iguales a la página de antes (con p = q, la nueva además borra las cuentas viejas: 63 de 63)

  @CA-TC024.12 @TC024-d @cumple
  Escenario: La página explica por qué algunas letras se abren sin la llave
    Dado un candado de la página con n y e
    Cuando una letra cumple que su número elevado a e es menor que n
    Entonces la página la nombra y muestra el ejemplo con números calculados por ella
    Y dice que por eso los candados de verdad le agregan relleno al mensaje
    # Medido: con 61 y 53, «2 × 2 × 2 × 2 × 2 × 2 × 2 = 128… ¡la B, sin la llave!» y «letras: B, C»
    # En los 420 pares, la lista de la página es igual al oráculo: 1 894 letras; 404 pares con ejemplo y 16 con «ninguna letra»
