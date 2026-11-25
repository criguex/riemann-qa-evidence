# language: es
# Registro previo: prereg/TC024-estres-de-candados.md
# Resultados: experiments/TC024/RESULTADOS.md
# Evidencia: evidence/TC024/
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

  @CA-TC024.1 @pendiente
  Escenario: Multiplicar dos primos tarda menos de un milisegundo
    Cuando multiplico p × q con p y q de 16 a 2048 bits, con int de Python y con gmpy2
    Entonces la mediana de cada caso es menor que 1 ms
    Y el mismo cronómetro ve más de 1 ms en la tentativa sobre un semiprimo de 40 bits
    Pero esto no dice nada de lo que cuesta volver atrás

  @CA-TC024.2 @pendiente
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

  @CA-TC024.3 @pendiente
  Escenario: Desde 56 bits, la biblioteca gana a ρ y ρ gana a la tentativa
    Cuando comparo las medianas de cada tamaño medido por varios métodos
    Entonces FLINT es más rápido que ρ y ρ más rápido que la tentativa

  @CA-TC024.4 @pendiente
  Escenario: Extrapolado a 2048 bits, ningún método medido termina antes que la edad del universo
    Dado el ajuste de cada método
    Cuando lo extrapolo a 1024 y 2048 bits en un núcleo de guerra
    Entonces a 2048 bits los tres dan más de 1,38·10¹⁰ años
    Y a 1024 bits los tres dan más de 10⁶ años
    Pero es una EXTRAPOLACIÓN, no una medición; la criba del cuerpo de números (GNFS) y muchas máquinas bajan mucho el número

  @CA-TC024.5 @pendiente
  Esquema del escenario: Los candados mal hechos de 2048 bits se abren de un golpe
    Dado el candado "<candado>" de 2048 bits
    Cuando lo ataco con Fermat, Pollard p − 1, tentativa hasta 2²⁴, ρ y FLINT, cada uno con su tope
    Entonces lo abre "<predicción>"
    Y la evidencia queda en "evidence/TC024/h3.json"

    Ejemplos:
      | candado                    | predicción                                                    |
      | M1 · p = q                 | Fermat en 1 iteración; FLINT en menos de 120 s                |
      | M2 · \|p − q\| ≈ 2⁵⁰⁰        | Fermat en 1 iteración                                         |
      | M3 · p − 1 liso            | Pollard p − 1 en 0,1 a 30 s                                    |
      | M4 · primo de 20 bits      | p − 1, tentativa y ρ; FLINT sin predicción                    |

  @CA-TC024.6 @pendiente
  Escenario: Un candado bien hecho del mismo tamaño no se abre
    Dado un candado de 2048 bits con p y q de 1024 bits al azar
    Cuando lo ataco con los mismos cinco ataques y los mismos topes
    Entonces ninguno lo abre
    Pero no abrirlo dentro de un tope no prueba que no se pueda abrir

  @CA-TC024.7 @pendiente
  Escenario: El guardián G1 de TC009 tiene un punto ciego con el primo chico
    Cuando reviso los cinco candados con G1 (|p − q| > 2^(nlen/2 − 100))
    Entonces rechaza M1 y M2 y deja pasar M3, M4 y el control

  @CA-TC024.8 @pendiente
  Escenario: El candado de la página no falla con lo que la interfaz deja hacer
    Dado el JavaScript de "site/candados.html" corrido en Node con un DOM falso
    Cuando pruebo los 441 pares de los <select>, mensajes vacíos, largos, con eñes y con HTML, y el espía con sus dos candados
    Entonces no se cae, no se cuelga ni da un resultado falso
    Y la evidencia queda en "evidence/TC024/h4.json"

  @CA-TC024.9 @pendiente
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

  @CA-TC024.10 @pendiente
  Escenario: Cada factorización se verifica y el verificador ve los factores falsos
    Cuando multiplico de vuelta cada factor hallado y pruebo su primalidad con FLINT y gmpy2
    Entonces no hay ninguna discrepancia
    Y el verificador rechaza f + 2, 1, n, un primo que no divide y un compuesto que divide
