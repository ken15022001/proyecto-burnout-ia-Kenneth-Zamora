# Analítica de Perfiles y Predicción de Burnout Asociado al Uso de Inteligencia Artificial

Este repositorio contiene el ecosistema analítico integral desarrollado para evaluar, modelar y segmentar el impacto del uso de herramientas de Inteligencia Artificial (IA) sobre el bienestar psicológico y académico (estrés, motivación y burnout) en una muestra estudiantil de 15,000 registros.

Proyecto desarrollado para el **Curso Preparatorio - Maestría en Ciencia de Datos** en la **Universidad Internacional del Ecuador (UIDE)**.

---

## 📊 Estructura del Proyecto

* **`src/estudio_de_IA.ipynb`**: Cuaderno de desarrollo donde se ejecutó el proceso de Extracción, Transformación y Carga (ETL), la imputación de datos nulos, el Análisis Exploratorio de Datos (EDA) y el entrenamiento de los modelos matemáticos.
* **`src/conexion_bd.py`**: Script modular de producción en Python que automatiza el pipeline de datos e implementa la carga de registros en el entorno relacional.
* **`data/proyecto_psicologia_ia.db`**: Base de datos relacional SQLite persistente que almacena los 15,000 registros enriquecidos con las predicciones y segmentaciones.
* **`INFORME_TECNICO_KENNETH_ZAMORA.pdf`**: Documentación académica formal detallada con todo el marco metodológico, visualizaciones estadísticas y análisis ético.

---

## 🛠️ Componentes Técnicos y Hallazgos Clave

### 1. Pipeline ETL e Imputación de Datos
* **Corrección de Ingesta**: Adaptación de la lectura de datos con Pandas corrigiendo separadores de origen (`sep=";"`).
* **Tratamiento de Nulos**: Imputación de variables numéricas mediante la **mediana** para evitar sesgos por outliers, y etiquetado de variables categóricas con la categoría `"Unknown"`.

### 2. Modelado Predictivo (Regresión Lineal Múltiple)
Se entrenó un modelo para predecir el `burnout_score` logrando los siguientes resultados métricos:
* **Coeficiente de Determinación ($R^2$):** `0.5639` (Explica el 56.39% de la variabilidad del burnout).
* **Margen de Error (RMSE):** `±1.38` puntos en la escala real de desgaste (1 al 10).
* **Impacto de Coeficientes ($\beta$):** 
  * `stress_level`: **0.5706** (Principal factor de riesgo directo).
  * `ai_dependency_score`: **0.2071** (Impacto positivo moderado independiente).
  * `motivation_score`: **-0.3617** (Potente factor protector inverso).

### 3. Segmentación Estratégica (Clustering K-Means)
A través del Método del Codo ($k=3$), se identificaron tres perfiles conductuales claros:
* **Cluster 0 (Equilibrado / Motivado):** Baja dependencia de IA (3.59), bajo estrés (3.43), alta motivación (5.89) y mínimo burnout (3.57).
* **Cluster 1 (Desgaste Tradicional):** Estrés más alto de la muestra (**5.88**), burnout alto (6.28), pero uso mínimo de IA (3.30). Desgaste por factores no tecnológicos.
* **Cluster 2 (Tecno-agotado / High-Tech Burnout):** Perfil crítico con la dependencia de IA más alta (**7.16**), la motivación más baja (**3.00**) y el burnout más severo (**7.03**). Evidencia el fenómeno de sobrecarga tecnológica.

### 4. Arquitectura de Datos
Los resultados e indicadores calculados fueron migrados mediante una función modular hacia una base de datos local SQLite (`analisis_usuarios`), dejando el repositorio listo para la integración con herramientas de Business Intelligence (Power BI / Tableau) y sistemas institucionales de alertas tempranas.

---

## 🚀 Cómo Ejecutar el Proyecto

### Prerrequisitos
Asegúrate de tener instalado Python 3.x y las siguientes librerías:
```bash
pip install pandas numpy matplotlib seaborn scikit-learn sqlite3