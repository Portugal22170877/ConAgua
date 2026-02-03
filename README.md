# 🌊 Proyecto de Análisis e Imputación de Datos - Conagua

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

Proyecto de análisis, imputación de datos faltantes y normalización aplicado a datos de calidad del agua de la Comisión Nacional del Agua (Conagua).

## 📋 Descripción

Este proyecto implementa y compara tres métodos diferentes de imputación de datos faltantes, evalúa su rendimiento mediante validación cruzada, y aplica dos técnicas de normalización sobre un dataset de 6,095 registros de monitoreo de calidad del agua.

### 🎯 Objetivos Cumplidos

1. ✅ **Análisis exploratorio** completo del conjunto de datos
2. ✅ **Implementación de 3 métodos de imputación** de datos faltantes
3. ✅ **Evaluación cuantitativa** de las imputaciones realizadas
4. ✅ **Normalización con 2 métodos** diferentes con explicación de diferencias

## 📊 Resultados Principales

- **Dataset**: 6,095 registros con 10 variables
- **Valores faltantes**: 52% en variable CAUDAL
- **Mejor método de imputación**: MICE (MAE = 1,764.91)
- **Método de normalización recomendado**: Z-Score (por presencia de outliers)

## 🛠️ Métodos Implementados

### Imputación de Datos

| Método | Descripción | MAE | Rendimiento |
|--------|-------------|-----|-------------|
| **Media/Mediana** | Imputación simple por promedio | 1,774.55 | Rápido |
| **KNN** | K-Nearest Neighbors (k=5) | 3,616.29 | Moderado |
| **MICE** | Imputación Iterativa Multivariada | **1,764.91** | ⭐ Mejor |

### Normalización

| Método | Rango | Uso Recomendado |
|--------|-------|-----------------|
| **Min-Max** | [0, 1] | Redes neuronales, sin outliers |
| **Z-Score** | Sin límite fijo | ML general, con outliers ⭐ |

## 📁 Estructura del Proyecto

```
Conagua/
├── analisis_imputacion.py          # Script principal completo
├── analisis_correlaciones.py       # Análisis de correlaciones entre variables
├── Datos para Imputación.csv       # Dataset original
├── datos_imputados_media.csv       # Resultados método Media
├── datos_imputados_knn.csv         # Resultados método KNN
├── datos_imputados_mice.csv        # Resultados método MICE
├── datos_normalizados_minmax.csv   # Normalización Min-Max
├── datos_estandarizados_zscore.csv # Estandarización Z-Score
├── 1_valores_faltantes.png         # Visualización de datos faltantes
├── 2_comparacion_distribuciones.png # Comparación de métodos
├── 3_comparacion_normalizacion.png  # Comparación normalización
├── 4_nitrogeno_vs_caudal.png       # Análisis de correlación
├── 5_mapa_correlaciones.png        # Mapa de calor de correlaciones
├── GUIA_DEL_PROYECTO.md            # Guía completa del proyecto
├── GUIA_DE_PRESENTACION.md         # Guía para presentación oral
└── RESUMEN_EJECUTIVO.md            # Resumen ejecutivo
```

## 🚀 Instalación y Uso

### Requisitos

- Python 3.8 o superior
- pip (gestor de paquetes de Python)

### Instalación

1. Clona este repositorio:
```bash
git clone https://github.com/TU_USUARIO/conagua-imputacion.git
cd conagua-imputacion
```

2. Crea un entorno virtual (recomendado):
```bash
python -m venv .venv
```

3. Activa el entorno virtual:
- **Windows**:
  ```bash
  .venv\Scripts\activate
  ```
- **Linux/Mac**:
  ```bash
  source .venv/bin/activate
  ```

4. Instala las dependencias:
```bash
pip install pandas numpy matplotlib seaborn scikit-learn
```

### Ejecución

Ejecuta el análisis completo:
```bash
python analisis_imputacion.py
```

Para análisis de correlaciones:
```bash
python analisis_correlaciones.py
```

## 📈 Visualizaciones

El proyecto genera automáticamente 5 gráficas profesionales:

1. **Valores Faltantes**: Distribución de datos faltantes por variable
2. **Comparación de Distribuciones**: Evaluación visual de métodos de imputación
3. **Comparación de Normalización**: Min-Max vs Z-Score
4. **Nitrógeno vs Caudal**: Análisis de correlación específica
5. **Mapa de Correlaciones**: Todas las correlaciones entre variables

## 📚 Documentación

- **[GUIA_DEL_PROYECTO.md](GUIA_DEL_PROYECTO.md)**: Explicación detallada de cada método y concepto
- **[GUIA_DE_PRESENTACION.md](GUIA_DE_PRESENTACION.md)**: Guía completa para presentación oral
- **[RESUMEN_EJECUTIVO.md](RESUMEN_EJECUTIVO.md)**: Resumen ejecutivo del proyecto

## 🔍 Metodología

### Evaluación de Imputaciones

Se utilizaron dos estrategias de evaluación:

1. **Validación Cruzada**: Eliminación artificial del 20% de datos completos para medir precisión
2. **Análisis de Distribuciones**: Comparación visual de distribuciones antes/después

### Métricas Utilizadas

- **MAE (Mean Absolute Error)**: Error absoluto promedio
- **RMSE (Root Mean Squared Error)**: Raíz del error cuadrático medio

## 🏆 Resultados Destacados

### Correlaciones Encontradas

- Nitrógeno vs Caudal: -0.0697 (débil negativa)
- Nitrógeno vs Fósforo: 0.927 (fuerte positiva)
- pH vs Oxígeno Disuelto: 0.531 (moderada positiva)

### Hallazgos Clave

- MICE captura mejor las relaciones multivariadas
- Z-Score es más robusto ante outliers extremos
- 55% de las filas tenían al menos un valor faltante

## 🤝 Contribuciones

Este es un proyecto académico, pero sugerencias y mejoras son bienvenidas.

## 📄 Licencia

Este proyecto está bajo la Licencia MIT. Ver `LICENSE` para más detalles.

## 👤 Autor

**Ivan Portugal**
- Proyecto: Análisis de Datos de Calidad del Agua
- Institución: [Tu Institución]
- Fecha: Febrero 2026

## 🙏 Agradecimientos

- **Conagua**: Por proporcionar el dataset de calidad del agua
- **Scikit-learn**: Por las implementaciones de imputación y normalización
- **Profesor**: [Nombre del profesor] por la guía y requisitos del proyecto

## 📞 Contacto

Para preguntas o comentarios sobre este proyecto, por favor abre un issue en este repositorio.

---

⭐ Si este proyecto te fue útil, considera darle una estrella en GitHub!
