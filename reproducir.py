"""Prepara el paquete de mHVSR y VS30 y, si se solicita, ejecuta sus análisis."""
from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile
from tempfile import TemporaryDirectory
import subprocess
import sys
import argparse

RAIZ = Path(__file__).resolve().parent
DESTINO = RAIZ / "VS30_Peru_v1.0.0"
PARTES = {'A_Proyecto_y_tablas.zip': 'b5de88e1e9dfdae5ba0f897b1b56d71acc236f58fb31b17abd173e7ca29872ee',
 'B_Calidad_y_armonizacion.zip': '0a884a6733dfc57835ccc6ce3babd26b525f5767a61e5f3905528f5d2d72d659',
 'C_Curvas_por_ventana.zip': 'e50b721881303b2ff7df669098923b7d532b1e367dcc68ee8e3e89d64c4fff8f',
 'D_HVSR_direccional.zip': '5904b1a96075be6020fc1b7e60d1eff52d061f484dc401084dfd56883163fef3'}


def extraer():
    for nombre, esperado in PARTES.items():
        ruta = RAIZ / nombre
        if not ruta.is_file():
            raise SystemExit(f"Falta {nombre}. Reúna los cuatro ZIP junto a este programa.")
        if sha256(ruta.read_bytes()).hexdigest() != esperado:
            raise SystemExit(f"El contenido de {nombre} cambió. Descargue de nuevo esa parte.")
    with TemporaryDirectory(dir=RAIZ) as temporal:
        base = Path(temporal)
        for nombre in PARTES:
            with ZipFile(RAIZ / nombre) as z:
                z.extractall(base)
        arbol = base / DESTINO.name
        archivos = [p for p in arbol.rglob('*') if p.is_file()]
        if len(archivos) != 127 or len([p for p in arbol.iterdir() if p.is_dir()]) != 9:
            raise SystemExit("Revise que las cuatro partes pertenezcan a la misma versión.")
        if DESTINO.is_symlink():
            raise SystemExit("El destino es un enlace. Use una carpeta de trabajo nueva.")
        if DESTINO.exists():
            for ruta in archivos:
                actual = DESTINO / ruta.relative_to(arbol)
                if not actual.is_file() or actual.read_bytes() != ruta.read_bytes():
                    raise SystemExit(f"Hay un archivo diferente o ausente en {actual}. "
                                     "Conserve su trabajo y vuelva a extraer en otra carpeta.")
        else:
            arbol.rename(DESTINO)
    print(f"Verificación correcta. 127 archivos en {DESTINO}", flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    grupo = parser.add_mutually_exclusive_group()
    grupo.add_argument("--extraer", action="store_true", help="Extraer y verificar sin ejecutar los análisis")
    grupo.add_argument("--completo", action="store_true", help="Incluir los ajustes y la validación anidada")
    args = parser.parse_args()
    extraer()
    if not args.extraer:
        orden = [sys.executable, str(DESTINO / "reproducir.py")]
        if args.completo:
            orden.append("--completo")
        sys.exit(subprocess.call(orden, cwd=DESTINO))
