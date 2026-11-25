-- Control C2e de TC018: el mismo teorema que C2a pero sin el nombre prohibido. Este SÍ tiene que compilar
-- (la guarda no falla por todo). No está en ninguna lean_lib; se compila con `lake env lean`.
import QAGuard.Alpoge

def otroNombre : Prop := True
theorem usa_otroNombre : otroNombre := trivial

#guard_alpoge usa_otroNombre
