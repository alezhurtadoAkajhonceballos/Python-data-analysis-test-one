# Análisis de datos de ventas retail — Andes Retail S.A.S.

![Python](https://img.shields.io/badge/Python-3.13-blue?logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-2.2-e70488)
![matplotlib](https://img.shields.io/badge/matplotlib-3.11-orange)
![Notebooks](https://img.shields.io/badge/Jupyter%20Notebooks-4-f37726?logo=jupyter&logoColor=white)
![Licencia MIT](https://img.shields.io/badge/License-MIT-green)
![Estado](https://img.shields.io/badge/Estado-completo-brightgreen)

Proyecto de **análisis exploratorio de datos (EDA)** construido desde cero:
generación de datos reproducibles, diagnóstico de calidad, limpieza
documentada, análisis con 14 visualizaciones, hallazgos de negocio y
recomendaciones — con **toda la evidencia** adjunta y lista para publicar en
GitHub.

> 📄 **Informe final con resultados:** [`reports/informe_final.md`](reports/informe_final.md)

---

## 🎯 Objetivos

1. Diagnosticar la calidad de los datos transaccionales de venta.
2. Construir un dataset confiable mediante un pipeline de limpieza
   reproducible y documentado.
3. Analizar tendencia, estacionalidad, categorías, geografía, canales y
   comportamiento del cliente.
4. Entregar hallazgos y recomendaciones accionables.

## 📊 Resultados destacados

| KPI | Valor |
|---|---|
| 💰 Ventas totales | **$14.614.827.350 COP** (27.165 transacciones) |
| 📈 Crecimiento interanual (Ene–Nov) | **+13,5 %** (2026 vs. 2025) |
| 🎯 Ticket promedio | $538.002 COP |
| 🏆 Categoría líder | Deportes (31,7 % de las ventas) |
| 🗺️ Región líder | Bogotá D.C. (27,5 %), Antioquia (23,3 %) |
| 🛒 Canal online | 35,6 % de las ventas |
| ⭐ Satisfacción | 4,18 / 5 |
| 🧹 Calidad | 27.846 → 27.165 filas (546 duplicados, 1.378 totales corregidos) |

**Hallazgo principal:** las ventas crecen de forma sana (+13,5 %) pero con
estacionalidad extrema (diciembre ≈ 2,3× febrero) y concentración tipo Pareto
(15 de 36 productos generan ~80 % de los ingresos).

## 🗂️ Estructura del repositorio

```
analisis-ventas-retail/
├── .github/workflows/analysis.yml   # CI: ejecuta todo el pipeline automáticamente
├── data/
│   ├── raw/ventas_raw.csv           # Dataset crudo (27.846 filas, 3,5 MB)
│   └── processed/ventas_limpio.csv  # Dataset limpio (27.165 filas, 21 columnas)
├── docs/evidencia/
│   ├── 01_diccionario_datos.md      # Diccionario de datos
│   ├── 02_metodologia.md            # Metodología (CRISP-DM adaptado)
│   ├── 03_registro_ejecucion.md     # Registro de ejecución y reproducibilidad
│   └── 04_informe_calidad.md        # Informe automático de calidad
├── notebooks/
│   ├── 01_exploracion_inicial.ipynb # Diagnóstico del dato crudo
│   ├── 02_limpieza_datos.ipynb      # Limpieza paso a paso
│   ├── 03_analisis_exploratorio.ipynb # EDA completo (14 figuras)
│   └── 04_hallazgos_y_recomendaciones.ipynb # KPIs, hallazgos y recomendaciones
├── reports/
│   ├── figures/                     # 14 figuras del análisis
│   └── informe_final.md             # Informe ejecutivo final
├── scripts/
│   └── reproduce.sh                 # Reproducción completa en 1 comando
├── src/
│   ├── generate_data.py             # Generador de datos (semilla 42)
│   ├── limpiar_datos.py             # Pipeline de limpieza (7 pasos)
│   └── utils.py                     # Utilidades de visualización
├── tests/
│   └── test_limpieza.py             # Pruebas unitarias del pipeline
├── LICENSE                          # Licencia MIT
├── README.md
└── requirements.txt
```

## 🛠️ Tecnologías

- **Python 3.13** · **pandas** · **numpy** — manipulación y análisis de datos
- **matplotlib** · **seaborn** — visualización
- **Jupyter Notebooks** — análisis narrativo con evidencia ejecutada
- **pytest** — pruebas unitarias
- **GitHub Actions** — integración continua que re-ejecuta todo el pipeline

## 🚀 Inicio rápido

```bash
# 1. Clona el repositorio
git clone https://github.com/TU-USUARIO/analisis-ventas-retail.git
cd analisis-ventas-retail

# 2. (Opcional) Crea un entorno virtual
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate

# 3. Instala dependencias
pip install -r requirements.txt

# 4. Abre los notebooks
jupyter notebook notebooks/
```

**Reproducción completa** (datos → limpieza → notebooks → pruebas):

```bash
bash scripts/reproduce.sh
```

Los datos se generan con semilla fija (`SEED = 42`), así que cada ejecución
produce exactamente los mismos resultados.

## 🔬 Flujo del análisis

| Paso | Notebook | Qué hace |
|---|---|---|
| 1️⃣ | [`01_exploracion_inicial.ipynb`](notebooks/01_exploracion_inicial.ipynb) | Diagnostica el dato crudo: faltantes, duplicados, inconsistencias |
| 2️⃣ | [`02_limpieza_datos.ipynb`](notebooks/02_limpieza_datos.ipynb) | Aplica el pipeline de limpieza y genera la evidencia de calidad |
| 3️⃣ | [`03_analisis_exploratorio.ipynb`](notebooks/03_analisis_exploratorio.ipynb) | EDA completo: 14 figuras (tendencia, categorías, regiones, canales…) |
| 4️⃣ | [`04_hallazgos_y_recomendaciones.ipynb`](notebooks/04_hallazgos_y_recomendaciones.ipynb) | Tablero de KPIs, hallazgos y recomendaciones |

## 🧾 Evidencia incluida

- ✅ **Notebooks ejecutados** con todas las salidas y gráficas visibles
- ✅ **14 figuras** exportadas en alta resolución (`reports/figures/`)
- ✅ **Informe final** con KPIs, hallazgos y recomendaciones
- ✅ **Informe de calidad de datos** generado automáticamente
- ✅ **Diccionario de datos**, metodología y registro de ejecución
- ✅ **Pruebas unitarias** del pipeline de limpieza
- ✅ **CI con GitHub Actions** que re-ejecuta el análisis en cada push

## 📈 Próximos pasos

1. Modelo de pronóstico de demanda por categoría (series temporales).
2. Segmentación de clientes (clustering por valor y frecuencia).
3. Dashboard interactivo en Streamlit.
4. Análisis de rentabilidad con variables de costo/margen.

## 📄 Licencia

Este proyecto está bajo la Licencia MIT — ver [`LICENSE`](LICENSE).
