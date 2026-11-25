-- Control C2 de TC018 (prereg/TC018-alpoge-mutantes-del-enunciado.md). Este archivo TIENE QUE FALLAR:
-- la guarda debe dar «guard: … depends on …». No está en ninguna lean_lib; se compila con `lake env lean`.
import QAGuard.Alpoge

namespace Otro
def allChi : Prop := True
end Otro
theorem usa_allChi : Otro.allChi := trivial

#guard_alpoge usa_allChi
