# language: es
# Registro previo: prereg/TC025-guardian-de-candados.md (commit 5d3a1b8)
# Resultados: experiments/TC025/RESULTADOS.md
# Evidencia: evidence/TC025/ (una corrida, código 0; 178 de 178 celdas como se predijo)
# Fuera del plan externo: sigue a TC009 (G1, M5) y a TC024-b (G1 deja pasar M3 y M4). Solo claves generadas aquí; ninguna llave real.
# «G3 de candados» no es G1 ni G2 de verificar.py.

@HU-CANDADOS @TC025 @guerra
Característica: Un guardián que ve los candados débiles
  Como quien genera claves RSA para las pruebas del repo
  Quiero un guardián que mire el tamaño de p y q, la lisura de p − 1 y q − 1, |p − q| y mcd(p − 1, e)
  Para que los candados mal hechos de TC024 no pasen, y para saber dónde no ve

  Antecedentes:
    Dado guerra con WSL2 Ubuntu 24.04, Python 3.12.3, python-flint 0.9.0 (FLINT 3.6.0) y gmpy2 2.3.2
    Y el guardián G3: G3a √2·2^1023 ≤ p, q ≤ 2^1024 − 1; G3b p − 1 y q − 1 no son 2²⁰-lisos; G3c |p − q| > 2⁹²⁴; G3d mcd(p − 1, e) = mcd(q − 1, e) = 1
    Y G3a, G3c y G3d salen de FIPS 186-5 (A.1.1 y A.1.3); G3b va más allá de FIPS

  @CA-TC025.1 @cumple
  Esquema del escenario: G3 rechaza los candados mal hechos de TC024 y acepta el de control
    Dado el candado "<candado>" de TC024, regenerado con su semilla y con e = 65537
    Cuando lo reviso con G3
    Entonces G3 "<veredicto>" y las partes que rechazan son "<partes>"
    Y la evidencia queda en "evidence/TC025/g3.json"

    Ejemplos:
      | candado               | veredicto | partes                          |
      | CONTROL               | acepta    | ninguna                         |
      | M1 · p = q            | rechaza   | G3c                             |
      | M2 · \|p − q\| ≈ 2⁵⁰⁰   | rechaza   | G3c                             |
      | M3 · p − 1 liso       | rechaza   | G3a (p y q) y G3b (p)           |
      | M4 · primo de 20 bits | rechaza   | G3a (p y q) y G3b (p)           |
    # Medido: los cinco como se predijo; regenerados idénticos a evidence/TC024-b/h3.json. G1 dejaba pasar M3 y M4

  @CA-TC025.2 @cumple
  Escenario: G3 acepta 5000 claves bien generadas y G3b no da falsas alarmas
    Dado 5000 claves de 2048 bits con e = 65537, hechas con los pasos de FIPS 186-5 A.1.3
    Cuando las reviso con G3
    Entonces G3 acepta las 5000
    Y G3b rechaza 0 de 10 000 primos, con un intervalo al 95 % de [0; 0,074 %] por clave
    Pero el generador ya impone G3a, G3c y G3d: lo que se mide es G3b; y el intervalo dice cuánto se pudo ver con N = 5000
    # Medido: 5000 de 5000 aceptadas; G3b 0 de 5000 (IC 95 % [0; 0,074 %]). Parte 2²⁰-lisa de p − 1: mediana 18,8 bits, máximo 108 bits

  @CA-TC025.3 @cumple
  Escenario: G3 cuesta milisegundos por clave; preguntarle lo mismo a Pollard cuesta segundos
    Cuando mido el tiempo de G3 entero en las 5000 claves y el de G3b′ (Pollard con la misma cota) en 1000
    Entonces la mediana de G3 está entre 0,5 y 20 ms
    Y la de G3b′ entre 0,5 y 5 s, con el mismo veredicto que G3b
    Pero la máquina es compartida
    # Medido: G3 2,63 ms (p95 4,56 ms); G3b′ 1,06 s, 1000 de 1000 con el mismo veredicto que G3b

  @CA-TC025.4 @cumple
  Esquema del escenario: Un p − 1 liso con el tamaño correcto solo lo ve G3b
    Dado la trampa "<trampa>": "<qué es>"
    Cuando la reviso con G3 y la ataco con Pollard p − 1 (B = 2²⁰)
    Entonces G3 rechaza solo por "<parte>"
    Y Pollard la abre en 0,1 a 60 s

    Ejemplos:
      | trampa | qué es                                    | parte   |
      | T0     | p − 1 2¹⁶-liso, p de 1024 bits ≥ √2·2^1023 | G3b (p) |
      | T0q    | lo mismo en q                             | G3b (q) |
    # Medido: T0 rechazada solo por G3b (p), Pollard la abre en 2,40 s; T0q solo por G3b (q), Pollard en 2,26 s

  @CA-TC025.5 @sobrevive
  Escenario: Un p − 1 casi liso pasa a G3b (punto ciego predicho)
    Dado la trampa T1: p − 1 = 2·r·∏ primos < 2¹⁶, con r primo entre 2²⁰ y 1,5·2²⁰
    Cuando la reviso con G3 y la ataco con Pollard p − 1
    Entonces G3 la acepta
    Y Pollard con B = 2²⁰ no la abre
    Y Pollard con B = 2²¹ la abre en 0,1 a 120 s
    Pero eso es el punto ciego de cualquier cota B: G3b solo cubre al atacante que usa esa cota
    # Medido: r = 1 215 647 (2^20,21); G3 acepta (SURVIVED, predicho); Pollard B = 2²⁰ no abre (2,46 s); B = 2²¹ abre en 4,82 s

  @CA-TC025.6 @cumple
  Esquema del escenario: Un p de 1024 bits que no llega a √2·2^1023 lo atrapa G3a
    Dado la trampa "<trampa>": "<qué es>"
    Cuando la reviso con G3
    Entonces G3 "<veredicto>"

    Ejemplos:
      | trampa | qué es                                              | veredicto           |
      | T2a    | el mayor primo menor que √2·2^1023                 | rechaza (solo G3a p) |
      | T2b    | un primo de 1024 bits al azar menor que √2·2^1023  | rechaza (solo G3a p) |
      | T2c    | el menor primo mayor o igual que √2·2^1023 (control) | acepta            |
    # Medido: T2a (1074 por debajo de la cota) y T2b (1,371·2^1023) rechazadas solo por G3a (p); T2c (36 por encima) aceptada

  @CA-TC025.7 @cumple
  Escenario: Con la cota en coma flotante, el guardián rechaza una clave buena en la frontera
    Dado el mutante MG-float: G3a con x ≥ math.sqrt(2) · 2.0**1023
    Cuando reviso T2a, T2b, T2c y las 5000 claves buenas
    Entonces rechaza T2a y T2b, y también T2c (falsa alarma: math.sqrt(2) redondea hacia arriba)
    Y acepta las 5000 claves buenas
    # Medido: como se predijo; la cota redondeada queda ≈ 2^969,8 por encima de la verdadera

  @CA-TC025.8 @sobrevive
  Escenario: Con e = 3, G3d atrapa mcd(p − 1, 3) = 3, pero G3 no mira el rango de e
    Dado la trampa T3 (e = 3, mcd(p − 1, 3) = 3) y el control T3c (e = 3, mcd = 1)
    Cuando las reviso con G3
    Entonces G3 rechaza T3 solo por G3d, y la clave no tiene d (3 no es invertible módulo mcm(p − 1, q − 1))
    Y G3 acepta T3c, aunque FIPS 186-5 pide 2¹⁶ < e < 2²⁵⁶ (hueco de G3, predicho)
    # Medido: T3 rechazada solo por G3d (p) y sin d; T3c aceptada por G3 (SURVIVED, predicho); el chequeo informativo «e en rango» rechaza las dos

  @CA-TC025.9 @cumple
  Escenario: Los controles del guardián responden
    Cuando regenero los candados de TC024, pruebo los primos con FLINT y comparo G3b y G3c con otra forma de calcularlos
    Entonces los candados son idénticos a evidence/TC024-b/h3.json
    Y todos los primos pasan FLINT
    Y el mcd repetido da lo mismo que dividir de a un primo, y G3c lo mismo que G1
    # Medido: C-REPRO 5 de 5; C-PRIMOS 26 de 26 (y 10 000 de 10 000 con BPSW); C-G3b 13 de 13 y 500 de 500; C-G3c 13 de 13 y 5000 de 5000
