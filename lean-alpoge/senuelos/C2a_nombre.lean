-- Control C2 de TC018 (prereg/TC018-alpoge-mutantes-del-enunciado.md). Este archivo TIENE QUE FALLAR:
-- la guarda debe dar «guard: … depends on …». No está en ninguna lean_lib; se compila con `lake env lean`.
import QAGuard.Alpoge

def critAll : Prop := True
theorem usa_critAll : critAll := trivial

#guard_alpoge usa_critAll
