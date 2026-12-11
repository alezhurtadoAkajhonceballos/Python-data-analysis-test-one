# Registro de ejecución

**Proyecto:** Análisis de ventas retail — *Andes Retail S.A.S.*
**Fecha de ejecución del pipeline completo:** 10 de diciembre de 2026

Este documento deja constancia del entorno y de los comandos con los que se
generó toda la evidencia del repositorio.

## Entorno de ejecución

| Componente | Versión |
|---|---|
| Python | 3.13 |
| pandas | 2.2.3 |
| numpy | 2.3.5 |
| matplotlib | 3.11.2 |
| seaborn | 0.13.2 |
| Jupyter / nbconvert / nbclient | versiones vigentes de `requirements.txt` |
| Sistema operativo | Linux (entorno sandbox) |

## Reproducibilidad

- **Semilla aleatoria:** `SEED = 42` (`src/generate_data.py`).
- El pipeline es **determinista**: re-ejecutar los comandos produce exactamente
  los mismos datos, las mismas limpiezas y las mismas figuras.

## Comandos ejecutados

```bash
# 1. Dependencias
pip install -r requirements.txt

# 2. Generación del dataset crudo (27.846 filas, 3,5 MB)
python src/generate_data.py

# 3. Pipeline de limpieza → dataset procesado + informe de calidad
python src/limpiar_datos.py

# 4. Ejecución de los notebooks (con salidas y figuras)
jupyter nbconvert --to notebook --execute --inplace notebooks/*.ipynb

# 5. Pruebas unitarias del pipeline
python -m pytest tests/ -q
```

> Atajo: `bash scripts/reproduce.sh` ejecuta los pasos 1–5 en orden.

## Artefactos generados

| Artefacto | Ruta | Verificación |
|---|---|---|
| Dataset crudo | `data/raw/ventas_raw.csv` | 27.846 filas × 14 columnas |
| Dataset procesado | `data/processed/ventas_limpio.csv` | 27.165 filas × 21 columnas |
| Informe de calidad | `docs/evidencia/04_informe_calidad.md` | 681 filas eliminadas, 1.378 totales corregidos |
| Notebooks ejecutados | `notebooks/*.ipynb` | 4 notebooks con salidas visibles |
| Figuras | `reports/figures/*.png` | 14 figuras en alta resolución |
| Informe final | `reports/informe_final.md` | KPIs y hallazgos |

## Resultados de las pruebas

Las pruebas unitarias (`tests/test_limpieza.py`) validan:

- Estandarización de categorías (variantes sucias → canónica).
- Tratamiento de regiones faltantes.
- Cálculo de `venta_total` según la regla de negocio.
- Eliminación de duplicados.
- Imputación de faltantes con los criterios documentados.
- Integridad del pipeline completo (sin duplicados, sin registros inválidos,
  totales consistentes).

## Verificación continua (CI)

El workflow `.github/workflows/analysis.yml` re-ejecuta los pasos 1–5 en cada
push y sube `reports/` y `docs/evidencia/` como artefacto de evidencia, de modo
que la reproducibilidad queda verificada automáticamente en GitHub.
