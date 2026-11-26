"""TC024-c · Corre analizar.py con H1, H2 y C-VER de TC024, el H3 de TC024-b y el H4 de TC024-c.

Uso:  python3 -I analizar_c.py <evidence/TC024> <evidence/TC024-b> <evidence/TC024-c>
Igual que analizar_b.py, con una carpeta más. Deja medianas.tsv, ajustes.json y veredictos.json en TC024-c.

(Docstring de analizar_b.py, del que es copia:) TC024-b · Corre analizar.py con H1, H2 y C-VER de TC024 y el H3 y el H4 repetidos de TC024-b.

Uso:  python3 -I analizar_b.py <evidence/TC024> <evidence/TC024-b>
Copia (no mueve) las entradas a una carpeta temporal, corre analizar.main() ahí y deja medianas.tsv, ajustes.json
y veredictos.json en la carpeta de TC024-b. Los archivos de TC024 no se tocan.
"""
import importlib.util
import shutil
import sys
import tempfile
from pathlib import Path

a, b, c = Path(sys.argv[1]), Path(sys.argv[2]), Path(sys.argv[3])
spec = importlib.util.spec_from_file_location("analizar", Path(__file__).with_name("analizar.py"))
analizar = importlib.util.module_from_spec(spec)
spec.loader.exec_module(analizar)
with tempfile.TemporaryDirectory() as tmp:
    t = Path(tmp)
    for f in ["h1.json", "cver.json", "h2_tentativa.tsv", "h2_tentativa.json", "h2_rho.tsv", "h2_rho.json", "h2_flint.tsv", "h2_flint.json"]:
        shutil.copy2(a / f, t / f)
    shutil.copy2(b / "h3.json", t / "h3.json")
    shutil.copy2(c / "h4.json", t / "h4.json")
    sys.argv = ["analizar.py", str(t)]
    analizar.main()
    for f in ["medianas.tsv", "ajustes.json", "veredictos.json"]:
        shutil.copy2(t / f, c / f)
