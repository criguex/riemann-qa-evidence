"""Convierte una grabación de `script -T` (texto + tiempos, formato clásico) en asciicast v2,
y de ahí en GIF (agg) y MP4 (ffmpeg). La velocidad se declara en el nombre y en el JSON.

Uso:  python3 -I tools/video_terminal.py <typescript[.gz]> <timing[.gz]> <salida sin extensión>
          [--velocidad 20] [--pausa-max 1.5] [--ancho 140] [--alto 36] [--titulo "B0 · build"] [--fps 10] [--crf 32]
Deja <salida>.cast, <salida>.gif, <salida>.mp4 y <salida>.video.json (hashes, velocidad, duración real).
"""
import argparse
import gzip
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path


def leer(ruta):
    datos = Path(ruta).read_bytes()
    return gzip.decompress(datos) if str(ruta).endswith(".gz") else datos


def sha256(ruta):
    return hashlib.sha256(Path(ruta).read_bytes()).hexdigest()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("typescript")
    ap.add_argument("timing")
    ap.add_argument("salida")
    ap.add_argument("--velocidad", type=float, default=20.0)
    ap.add_argument("--pausa-max", type=float, default=1.5)
    ap.add_argument("--ancho", type=int, default=140)
    ap.add_argument("--alto", type=int, default=36)
    ap.add_argument("--titulo", default="")
    ap.add_argument("--fps", type=int, default=10)
    ap.add_argument("--crf", type=int, default=32)
    a = ap.parse_args()

    texto = leer(a.typescript)
    # `script` escribe una línea de cabecera («Script started …») que no cuenta en los tiempos.
    if texto.startswith(b"Script started"):
        texto = texto.split(b"\n", 1)[1] if b"\n" in texto else b""
    eventos, t, pos = [], 0.0, 0
    for linea in leer(a.timing).decode().splitlines():
        partes = linea.split()
        if len(partes) != 2:
            continue
        retraso, n = float(partes[0]), int(partes[1])
        t += retraso
        trozo = texto[pos:pos + n]
        pos += n
        if trozo:
            eventos.append([round(t, 3), "o", trozo.decode("utf-8", errors="replace").replace("\n", "\r\n")])
    salida = Path(a.salida)
    salida.parent.mkdir(parents=True, exist_ok=True)
    cast = salida.with_suffix(".cast")
    with cast.open("w", encoding="utf-8") as f:
        f.write(json.dumps({"version": 2, "width": a.ancho, "height": a.alto, "title": a.titulo}) + "\n")
        for e in eventos:
            f.write(json.dumps(e, ensure_ascii=False) + "\n")

    gif, mp4 = salida.with_suffix(".gif"), salida.with_suffix(".mp4")
    subprocess.run(["agg", "--speed", str(a.velocidad), "--idle-time-limit", str(a.pausa_max),
                    "--font-size", "13", "--theme", "monokai", "--fps-cap", str(a.fps), str(cast), str(gif)], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(gif), "-movflags", "+faststart",
                    "-pix_fmt", "yuv420p", "-c:v", "libx264", "-crf", str(a.crf), "-preset", "slow", "-vf", "scale=trunc(iw/2)*2:trunc(ih/2)*2", str(mp4)], check=True)
    info = {"typescript": {"ruta": a.typescript, "sha256": sha256(a.typescript)},
            "timing": {"ruta": a.timing, "sha256": sha256(a.timing)},
            "duracion_real_s": round(t, 1), "eventos": len(eventos), "bytes_usados": pos, "bytes_texto": len(texto),
            "velocidad": a.velocidad, "pausa_max_s": a.pausa_max, "fps": a.fps, "crf": a.crf,
            "aviso": f"Video acelerado {a.velocidad:g}× y con pausas recortadas a {a.pausa_max:g} s: no muestra el tiempo real.",
            "cast": sha256(cast), "gif": sha256(gif), "mp4": sha256(mp4)}
    salida.with_suffix(".video.json").write_text(json.dumps(info, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: info[k] for k in ("duracion_real_s", "eventos", "velocidad")}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    if not shutil.which("agg") or not shutil.which("ffmpeg"):
        sys.exit("faltan agg o ffmpeg")
    sys.exit(main())
