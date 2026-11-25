"""Convierte una grabación asciicast (.cast de asciinema) en GIF (agg) y MP4 (ffmpeg).
La velocidad se declara en el JSON. Es la versión para .cast directo de tools/video_terminal.py.

Uso:  python3 -I tools/video_cast.py <entrada.cast> <salida sin extensión> [--velocidad 1] [--pausa-max 1.5] [--ultimo-cuadro 8]
Deja <salida>.gif, <salida>.mp4 y <salida>.video.json (hashes, velocidad, duración real).
"""
import argparse
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path


def sha256(ruta):
    return hashlib.sha256(Path(ruta).read_bytes()).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cast")
    ap.add_argument("salida")
    ap.add_argument("--velocidad", type=float, default=1.0)
    ap.add_argument("--pausa-max", type=float, default=1.5)
    ap.add_argument("--ultimo-cuadro", type=float, default=8.0, help="segundos que queda el último cuadro")
    a = ap.parse_args()
    lineas = Path(a.cast).read_text(encoding="utf-8").splitlines()
    cabecera = json.loads(lineas[0])
    eventos = [json.loads(l) for l in lineas[1:] if l.strip()]
    duracion = eventos[-1][0] if eventos else 0.0
    salida = Path(a.salida)
    salida.parent.mkdir(parents=True, exist_ok=True)
    gif, mp4 = salida.with_suffix(".gif"), salida.with_suffix(".mp4")
    for f in (gif, mp4):
        f.unlink(missing_ok=True)
    subprocess.run(["agg", "--speed", str(a.velocidad), "--idle-time-limit", str(a.pausa_max),
                    "--last-frame-duration", str(a.ultimo_cuadro),
                    "--font-size", "14", "--theme", "monokai", a.cast, str(gif)], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(gif), "-movflags", "+faststart",
                    "-pix_fmt", "yuv420p", "-vf", "fps=10,scale=trunc(iw/2)*2:trunc(ih/2)*2", str(mp4)], check=True)
    info = {"cast": {"ruta": a.cast, "sha256": sha256(a.cast), "version": cabecera.get("version"),
                     "ancho": cabecera.get("width"), "alto": cabecera.get("height"), "titulo": cabecera.get("title")},
            "duracion_real_s": round(duracion, 1), "eventos": len(eventos),
            "velocidad": a.velocidad, "pausa_max_s": a.pausa_max, "ultimo_cuadro_s": a.ultimo_cuadro,
            "aviso": f"Velocidad {a.velocidad:g}×, pausas recortadas a {a.pausa_max:g} s (las esperas del build se ven cortas) y último cuadro fijo {a.ultimo_cuadro:g} s: no muestra el tiempo real.",
            "agg": subprocess.run(["agg", "--version"], capture_output=True, text=True).stdout.strip(),
            "gif": sha256(gif), "mp4": sha256(mp4)}
    salida.with_suffix(".video.json").write_text(json.dumps(info, ensure_ascii=False, indent=1), encoding="utf-8")
    info["duracion_video_s"] = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(mp4)], capture_output=True, text=True).stdout.strip() or 0)
    salida.with_suffix(".video.json").write_text(json.dumps(info, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: info[k] for k in ("duracion_real_s", "duracion_video_s", "eventos", "velocidad")}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    if not shutil.which("agg") or not shutil.which("ffmpeg"):
        sys.exit("faltan agg o ffmpeg")
    sys.exit(main())
