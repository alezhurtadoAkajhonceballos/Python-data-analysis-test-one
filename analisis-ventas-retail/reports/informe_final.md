# Informe final — Análisis de ventas retail

**Proyecto:** Análisis exploratorio de datos de ventas — *Andes Retail S.A.S.*
**Periodo analizado:** 1 de enero de 2025 – 30 de noviembre de 2026
**Fecha del informe:** 10 de diciembre de 2026
**Autor:** Proyecto de análisis de datos (portfolio)

---

## 1. Resumen ejecutivo

Se analizaron **27.165 transacciones limpias** (27.846 registros crudos) de una
cadena de retail colombiana con 36 productos, 6 categorías, 6 regiones y 3
canales de venta. El negocio vendió **$14.614.827.350 COP** en el periodo, con
un ticket promedio de **$538.002** y un crecimiento interanual de **+13,5 %**
(enero–noviembre 2026 vs. 2025).

| KPI | Valor |
|---|---|
| Ventas totales | $14.614.827.350 COP |
| Transacciones analizadas | 27.165 |
| Unidades vendidas | 92.661 |
| Ticket promedio | $538.002 COP |
| Crecimiento Ene–Nov (2026 vs. 2025) | **+13,5 %** |
| Mes pico | Diciembre 2025 ($1.002.579.450) |
| Mes más bajo | Febrero 2025 ($438.236.500) |
| Categoría líder | Deportes (31,7 % de las ventas) |
| Región líder | Bogotá D.C. (27,5 %), seguida de Antioquia (23,3 %) |
| Participación del canal online | 35,6 % |
| Concentración Pareto | 15 de 36 productos ≈ 80 % de las ventas |
| Satisfacción promedio | 4,18 / 5 |

---

## 2. Contexto y objetivos

*Andes Retail S.A.S.* es una cadena de tiendas con presencia en 6 regiones de
Colombia y ventas por tres canales (tienda física, online y catálogo). El
objetivo del proyecto fue:

1. Diagnosticar la calidad de los datos transaccionales.
2. Construir un dataset confiable y reproducible.
3. Caracterizar el comportamiento de las ventas (tendencia, estacionalidad,
   categorías, geografía, canales y métodos de pago).
4. Entregar hallazgos y recomendaciones accionables para el negocio.

> **Nota de transparencia:** los datos son sintéticos (generados con semilla
> fija 42 mediante `src/generate_data.py`) e incluyen problemas de calidad
> inyectados deliberadamente. El análisis y las conclusiones reflejan los
> patrones de este dataset.

---

## 3. Preparación y calidad de datos

El pipeline de limpieza (`src/limpiar_datos.py`, ejecutado en el
[Notebook 02](../notebooks/02_limpieza_datos.ipynb)) transformó **27.846 → 27.165
filas** aplicando criterios documentados (detalle completo en
[docs/evidencia/04_informe_calidad.md](../docs/evidencia/04_informe_calidad.md)):

| Acción | Registros afectados |
|---|---|
| Duplicados exactos eliminados | 546 |
| Categorías unificadas (31 variantes → 6 canónicas) | todo el dataset |
| Cantidades no positivas eliminadas (devoluciones mal registradas) | 81 |
| Precios no positivos eliminados | 54 |
| Descuentos faltantes imputados a 0 | 543 |
| Regiones faltantes imputadas a "Sin región" | 273 |
| Calificaciones faltantes conservadas como `NaN` (no imputadas) | 815 |
| `venta_total` recalculados por no cumplir la fórmula oficial | 1.378 |

Regla de negocio aplicada: `venta_total = cantidad × precio_unitario × (1 − descuento)`.

---

## 4. Análisis y visualizaciones

Todas las figuras están en [`reports/figures/`](figures/) y se reproducen con los
notebooks.

### 4.1 Evolución de las ventas

![Ventas mensuales](figures/01_ventas_mensuales.png)

- Crecimiento sostenido con **estacionalidad marcada**: pico en diciembre
  ($1.002 millones en diciembre de 2025) y repunte a mitad de año.
- Enero–noviembre de 2026 supera en **+13,5 %** al mismo periodo de 2025.

### 4.2 Categorías y productos

![Ventas por categoría](figures/02_ventas_por_categoria.png)

![Top 10 productos](figures/03_top10_productos.png)

![Pareto de productos](figures/14_pareto_productos.png)

- **Deportes lidera en ingresos (31,7 %)** impulsado por productos de ticket
  alto (Bicicleta Urbana, Raqueta de Tenis); Electrónica la sigue de cerca
  (Tablet 10", Smartwatch).
- **Concentración tipo Pareto:** 15 de 36 productos (≈ 40 % del portafolio)
  generan cerca del **80 %** de las ventas.

### 4.3 Geografía

![Ventas por región](figures/04_ventas_por_region.png)

![Ticket promedio por región](figures/11_ticket_promedio_region.png)

- **Bogotá D.C. (27,5 %) y Antioquia (23,3 %)** concentran más de la mitad de
  los ingresos.
- El **Eje Cafetero lidera el ticket promedio ($577.287)** seguido de
  Santanderes ($565.787): menor volumen pero ventas de mayor valor por
  transacción.

### 4.4 Estacionalidad y patrones semanales

![Heatmap mes × día](figures/05_heatmap_mes_dia.png)

![Estacionalidad mensual](figures/12_estacionalidad_mensual.png)

- Diciembre y julio son los meses más fuertes; febrero–marzo los más débiles.
- Los **viernes y sábados** concentran las ventas de todos los meses.

### 4.5 Distribuciones y correlaciones

![Distribución venta_total](figures/06_distribucion_venta_total.png)

![Boxplot por categoría](figures/07_boxplot_categoria.png)

![Correlaciones](figures/08_correlacion.png)

- La distribución de `venta_total` es asimétrica: muchas transacciones
  pequeñas y una cola de tickets altos (Electrónica y Deportes).

### 4.6 Canales, pagos y satisfacción

![Ventas por canal](figures/09_ventas_por_canal.png)

![Métodos de pago](figures/10_metodos_pago.png)

![Satisfacción](figures/13_satisfaccion_cliente.png)

- **Tienda física 54,4 % / Online 35,6 % / Catálogo 10,1 %.** El canal digital
  ya es estructural.
- La tarjeta de crédito es el método de pago líder; PSE/Nequi muestra adopción
  creciente.
- Satisfacción promedio **4,18/5**, con calificaciones concentradas en 4 y 5.

---

## 5. Hallazgos clave

1. **Crecimiento saludable:** +13,5 % interanual (Ene–Nov), con aceleración en
   el segundo semestre de 2026.
2. **Estacionalidad marcada:** diciembre es 2,3× el mes más bajo (febrero); la
   planificación de inventario y personal debe anticipar noviembre–diciembre y
   las campañas de mitad de año.
3. **Portafolio concentrado:** ~40 % de los productos genera ~80 % de las
   ventas (alto riesgo de dependencia).
4. **Motor geográfico dual:** Bogotá + Antioquia aportan volumen; Eje Cafetero
   + Santanderes aportan ticket alto.
5. **Canal online estructural:** 35,6 % de las ventas y creciendo.
6. **Categorías estrella:** Deportes (31,7 %) y Electrónica lideran en ingresos;
   Alimentos y Belleza se apoyan en transacciones de ticket menor.
7. **Satisfacción alta pero vigilante:** promedio 4,18/5; las categorías de
   ticket alto muestran mayor dispersión.

## 6. Recomendaciones

1. **Proteger la temporada pico:** planificar inventario, personal y logística
   con antelación para noviembre–diciembre y mitad de año.
2. **Programa de lealtad regional:** defender el liderazgo en
   Bogotá/Antioquia y potenciar el ticket en Eje Cafetero/Santanderes con
   ventas cruzadas.
3. **Invertir en el canal online:** experiencia digital, logística de última
   milla y personalización.
4. **Gestión de portafolio ABC:** clasificar productos, negociar con
   proveedores de la clase A y revisar la cola larga que no rota.
5. **Control de descuentos:** usar la fórmula oficial como única fuente de
   verdad (1.378 totales heredados estaban corruptos) y auditar
   descuento–volumen.
6. **Monitoreo de satisfacción:** tablero mensual de calificaciones por
   categoría, con foco en categorías de ticket alto.

---

## 7. Limitaciones

- Datos **sintéticos**: patrones realistas, pero no ventas reales de una
  empresa específica.
- No hay variables de costo/margen: el análisis se enfoca en ingresos.
- Las 815 calificaciones faltantes (~3 %) se excluyen de los promedios de
  satisfacción.

## 8. Próximos pasos

1. Pronóstico de demanda (series temporales) por categoría.
2. Segmentación de clientes (clustering por valor y frecuencia).
3. Dashboard interactivo (Streamlit) por región y canal.
4. Incorporación de costos para análisis de rentabilidad.

---

## 9. Evidencia y reproducibilidad

| Evidencia | Archivo |
|---|---|
| Diagnóstico inicial de datos | [notebooks/01_exploracion_inicial.ipynb](../notebooks/01_exploracion_inicial.ipynb) |
| Proceso de limpieza paso a paso | [notebooks/02_limpieza_datos.ipynb](../notebooks/02_limpieza_datos.ipynb) |
| Análisis exploratorio (14 figuras) | [notebooks/03_analisis_exploratorio.ipynb](../notebooks/03_analisis_exploratorio.ipynb) |
| Hallazgos y recomendaciones | [notebooks/04_hallazgos_y_recomendaciones.ipynb](../notebooks/04_hallazgos_y_recomendaciones.ipynb) |
| Informe de calidad de datos | [docs/evidencia/04_informe_calidad.md](../docs/evidencia/04_informe_calidad.md) |
| Diccionario de datos | [docs/evidencia/01_diccionario_datos.md](../docs/evidencia/01_diccionario_datos.md) |
| Metodología | [docs/evidencia/02_metodologia.md](../docs/evidencia/02_metodologia.md) |
| Registro de ejecución | [docs/evidencia/03_registro_ejecucion.md](../docs/evidencia/03_registro_ejecucion.md) |
| Figuras del análisis | [reports/figures/](figures/) |
| Pruebas unitarias del pipeline | [tests/test_limpieza.py](../tests/test_limpieza.py) |

Para reproducir todo el proyecto: `bash scripts/reproduce.sh`
