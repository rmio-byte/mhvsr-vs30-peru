# mHVSR y VS30 en el Perú · Datos y código v1.0.0

Rocío Alexandra Mio Huamani y Ana Mayhua Vera  
Universidad Nacional de San Agustín de Arequipa, Perú

El estudio evalúa la transferencia a estaciones Raspberry Shake del Perú de modelos de VS30 entrenados con información de Estados Unidos. Solo R706F cumple los dos filtros de aplicabilidad definidos en el estudio. Las estimaciones son exploratorias. Las mediciones de referencia disponibles en Cusco se encuentran a 216–309 m de la ubicación pública de la estación.

## Consultar el material

Descargue el repositorio completo y abra una terminal en la carpeta que contiene `reproducir.py` y los cuatro ZIP. Con Python 3.12 puede recuperar los 127 archivos del estudio sin instalar bibliotecas adicionales.

```powershell
python reproducir.py --extraer
```

El programa comprueba las cuatro partes y reúne las nueve carpetas en `VS30_Peru_v1.0.0`. Abra allí `Indice_tablas.csv` para localizar las 17 tablas del artículo y las 21 del suplemento. El archivo `README.md` de esa carpeta detalla las fuentes, los métodos, las limitaciones y la relación con las secciones del manuscrito. También puede extraer los cuatro ZIP en un mismo directorio conservando sus rutas internas.

| Archivo | Contenido |
| --- | --- |
| `A_Proyecto_y_tablas.zip` | Documentación, archivos de control, adquisición, validación USGS, calibración costera, cartografía, scripts, suplemento y tablas del artículo. |
| `B_Calidad_y_armonizacion.zip` | Controles de las ventanas de 50 s, PSD y armonización de 600 s. |
| `C_Curvas_por_ventana.zip` | Curvas de mHVSR por ventana en la carpeta 02. |
| `D_HVSR_direccional.zip` | Amplitudes por dirección en la carpeta 02. |

Los scripts [analisis_respuesta_VS30.py](analisis_respuesta_VS30.py) y [verificacion_VS30.py](verificacion_VS30.py) se ofrecen también en la raíz para facilitar su lectura. Las copias idénticas de la carpeta 07 se utilizan en la reproducción.

## Reproducir los cálculos

Desde la misma terminal, en Windows con PowerShell, ejecute estas instrucciones por separado.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe reproducir.py --completo
```

En macOS o Linux use `python3.12` para crear el entorno y `.venv/bin/python` para los pasos siguientes. La opción `--completo` añade los ajustes por bloques, la validación anidada y la prueba de recalibración costera. La ejecución sin opciones realiza las comprobaciones básicas desde las matrices. Los resultados se guardan en `VS30_Peru_v1.0.0/resultados_locales/` y pueden renovarse en cada ejecución.

Esta distribución conserva datos derivados y resultados de consulta. Las formas de onda originales y los informes externos completos se consultan en sus fuentes. La prueba de reproducción se limita a los cálculos descritos en la documentación del paquete. Para citar los datos y el código, consulte [CITATION.cff](CITATION.cff).
