# Metodología

**Proyecto:** Análisis de ventas retail — *Andes Retail S.A.S.*

El proyecto sigue un enfoque adaptado de **CRISP-DM** (*Cross-Industry Standard
Process for Data Mining*), con énfasis en la trazabilidad: cada fase deja
artefactos verificables en el repositorio.

## Fases del proyecto

### 1. Comprensión del negocio
- **Situación:** cadena de retail colombiana con ventas por 3 canales,
  6 regiones y 36 productos (enero 2025 – noviembre 2026).
- **Objetivos:** diagnosticar calidad de datos, analizar el comportamiento de
  las ventas y entregar recomendaciones accionables.
- **Criterio de éxito:** un análisis reproducible con evidencia completa y
  conclusiones trazables a los datos.

### 2. Comprensión de los datos
- El dataset se genera con `src/generate_data.py` (semilla fija `42`), lo que
  garantiza reproducibilidad total e incluye problemas de calidad inyectados
  deliberadamente (duplicados, faltantes, textos inconsistentes, registros
  inválidos y totales corruptos) típicos de sistemas transaccionales reales.
- **Evidencia:** [`notebooks/01_exploracion_inicial.ipynb`](../../notebooks/01_exploracion_inicial.ipynb)
  y [`01_diccionario_datos.md`](01_diccionario_datos.md).

### 3. Preparación de los datos
- Pipeline de 7 pasos implementado en `src/limpiar_datos.py`:
  1. Eliminación de duplicados
  2. Estandarización de textos y categorías
  3. Conversión y validación de fechas
  4. Filtrado de registros inválidos (cantidad ≤ 0, precio ≤ 0)
  5. Imputación de faltantes con criterios documentados
  6. Recálculo de `venta_total` con la fórmula oficial
  7. Creación de columnas temporales
- **Evidencia:** [`notebooks/02_limpieza_datos.ipynb`](../../notebooks/02_limpieza_datos.ipynb)
  y [`04_informe_calidad.md`](04_informe_calidad.md) (generado automáticamente).

### 4. Análisis exploratorio (EDA)
- Estadísticas descriptivas, KPIs de negocio y 14 visualizaciones:
  tendencia y estacionalidad, categorías, productos (Pareto), geografía,
  canales, métodos de pago, distribuciones, correlaciones y satisfacción.
- **Evidencia:** [`notebooks/03_analisis_exploratorio.ipynb`](../../notebooks/03_analisis_exploratorio.ipynb)
  y figuras en [`reports/figures/`](../../reports/figures/).

### 5. Evaluación
- Contraste de hallazgos con los KPIs calculados desde los datos limpios.
- Verificación automatizada del pipeline mediante pruebas unitarias
  (`tests/test_limpieza.py`).
- **Evidencia:** [`notebooks/04_hallazgos_y_recomendaciones.ipynb`](../../notebooks/04_hallazgos_y_recomendaciones.ipynb)
  y [`reports/informe_final.md`](../../reports/informe_final.md).

### 6. Entrega
- Informe final ejecutivo, recomendaciones, y repositorio listo para GitHub
  con integración continua (`.github/workflows/analysis.yml`) que re-ejecuta
  todo el pipeline en cada push.

## Criterios de calidad de datos

| Criterio | Regla aplicada |
|---|---|
| Unicidad | Sin filas exactamente repetidas |
| Validez | `cantidad > 0`, `precio_unitario > 0`, `descuento ∈ [0, 0.5]`, `calificacion ∈ [1, 5] ∪ {NaN}` |
| Consistencia | `venta_total = cantidad × precio_unitario × (1 − descuento)` en el 100 % de las filas |
| Completitud | Faltantes tratados con criterio explícito y documentado por campo |
| Estandarización | Un único valor canónico por categoría, canal, método de pago y región |

## Herramientas

- Python 3.13, pandas, numpy, matplotlib, seaborn, Jupyter, pytest,
  GitHub Actions.
- Todo el código es determinista (semilla fija) y no depende de servicios
  externos.
