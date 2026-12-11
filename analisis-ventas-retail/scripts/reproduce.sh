#!/usr/bin/env bash
# Reproducción completa del proyecto de análisis de ventas retail.
# Uso: bash scripts/reproduce.sh
set -euo pipefail
cd "$(dirname "$0")/.."

echo "==> [1/5] Instalando dependencias..."
pip install -r requirements.txt

echo "==> [2/5] Generando datos crudos (semilla 42)..."
python src/generate_data.py

echo "==> [3/5] Ejecutando pipeline de limpieza..."
python src/limpiar_datos.py

echo "==> [4/5] Ejecutando notebooks (evidencia)..."
jupyter nbconvert --to notebook --execute --inplace notebooks/*.ipynb --ExecutePreprocessor.timeout=600

echo "==> [5/5] Ejecutando pruebas unitarias..."
python -m pytest tests/ -q

echo ""
echo "¡Listo! Artefactos generados:"
echo "  - data/processed/ventas_limpio.csv"
echo "  - docs/evidencia/04_informe_calidad.md"
echo "  - reports/figures/*.png"
echo "  - notebooks/*.ipynb (ejecutados)"
