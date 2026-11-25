-- Control C2 de TC018 (prereg/TC018-alpoge-mutantes-del-enunciado.md). Este archivo TIENE QUE FALLAR:
-- la guarda debe dar «guard: … depends on …». No está en ninguna lean_lib; se compila con `lake env lean`.
-- Aquí se usa la guarda original `#guard_independent`, sin cambios.
import QAGuard.Guard

def critAll : Prop := True
theorem usa_critAll : critAll := trivial

#guard_independent usa_critAll of critAll
