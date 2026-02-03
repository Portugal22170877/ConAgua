"""
PROYECTO DE ANÁLISIS E IMPUTACIÓN DE DATOS
Autor: Ivan Portugal
Fecha: 3 de febrero de 2026

Este script realiza:
1. Análisis exploratorio del conjunto de datos
2. Implementación de 3 métodos de imputación de datos faltantes
3. Evaluación de las imputaciones
4. Normalización de datos con 2 métodos diferentes
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.impute import SimpleImputer, KNNImputer
from sklearn.experimental import enable_iterative_imputer
from sklearn.impute import IterativeImputer
from sklearn.preprocessing import MinMaxScaler, StandardScaler
from sklearn.metrics import mean_squared_error, mean_absolute_error
import warnings
warnings.filterwarnings('ignore')

# Configurar estilo de gráficas
sns.set_style("whitegrid")
plt.rcParams['figure.figsize'] = (12, 6)

print("="*80)
print("PROYECTO DE ANÁLISIS E IMPUTACIÓN DE DATOS")
print("="*80)

# ============================================================================
# 1. CARGA Y ANÁLISIS EXPLORATORIO DE DATOS
# ============================================================================
print("\n" + "="*80)
print("1. ANÁLISIS EXPLORATORIO DE DATOS")
print("="*80)

# Cargar datos
df = pd.read_csv('Datos para Imputación.csv')
print("\n✓ Datos cargados exitosamente")

# Información básica
print(f"\n📊 Dimensiones del dataset: {df.shape[0]} filas x {df.shape[1]} columnas")
print("\n📋 Nombres de las columnas:")
for i, col in enumerate(df.columns, 1):
    print(f"   {i}. {col}")

# Tipos de datos
print("\n🔢 Tipos de datos:")
print(df.dtypes)

# Primeras filas
print("\n👀 Primeras 5 filas del dataset:")
print(df.head())

# Convertir columnas numéricas (algunas pueden tener valores como '<5' o '<10')
print("\n⚙️ Procesando datos numéricos...")
columnas_numericas = ['CONDUC_CAMPO', 'PH_CAMPO', 'TEMP_AGUA', 'OD_%', 'SST', 'N_TOT', 'P_TOT', 'CAUDAL']

for col in columnas_numericas:
    if col in df.columns:
        # Convertir valores como '<5' a NaN temporalmente
        df[col] = pd.to_numeric(df[col].astype(str).str.replace('<', ''), errors='coerce')

# Análisis de valores faltantes
print("\n❌ ANÁLISIS DE VALORES FALTANTES:")
print("-" * 60)
missing_data = pd.DataFrame({
    'Columna': df.columns,
    'Valores Faltantes': df.isnull().sum(),
    'Porcentaje (%)': (df.isnull().sum() / len(df) * 100).round(2)
})
missing_data = missing_data[missing_data['Valores Faltantes'] > 0].sort_values('Valores Faltantes', ascending=False)
print(missing_data.to_string(index=False))

# Estadísticas descriptivas
print("\n📈 ESTADÍSTICAS DESCRIPTIVAS:")
print("-" * 60)
print(df[columnas_numericas].describe().round(2))

# Visualización de valores faltantes
plt.figure(figsize=(12, 6))
missing_percent = (df.isnull().sum() / len(df) * 100).sort_values(ascending=False)
missing_percent = missing_percent[missing_percent > 0]
plt.bar(range(len(missing_percent)), missing_percent.values)
plt.xticks(range(len(missing_percent)), missing_percent.index, rotation=45, ha='right')
plt.ylabel('Porcentaje de valores faltantes (%)')
plt.title('Distribución de Valores Faltantes por Columna')
plt.tight_layout()
plt.savefig('1_valores_faltantes.png', dpi=300, bbox_inches='tight')
print("\n✓ Gráfica guardada: 1_valores_faltantes.png")
plt.close()

# ============================================================================
# 2. IMPLEMENTACIÓN DE 3 MÉTODOS DE IMPUTACIÓN
# ============================================================================
print("\n" + "="*80)
print("2. IMPLEMENTACIÓN DE MÉTODOS DE IMPUTACIÓN")
print("="*80)

# Preparar datos solo con columnas numéricas para imputación
df_numeric = df[columnas_numericas].copy()

# Crear una copia del dataset original para comparación posterior
df_original_with_missing = df_numeric.copy()

# Para evaluar los métodos, vamos a crear un conjunto de datos de prueba
# Primero, guardamos las posiciones de los valores faltantes reales
mask_missing = df_numeric.isnull()

# Separar datos completos para validación
df_complete = df_numeric.dropna()
print(f"\n📊 Filas completas (sin valores faltantes): {len(df_complete)}")
print(f"📊 Filas con valores faltantes: {len(df_numeric) - len(df_complete)}")

# ----------------------------------------------------------------------------
# MÉTODO 1: IMPUTACIÓN POR MEDIA/MEDIANA
# ----------------------------------------------------------------------------
print("\n" + "-"*80)
print("MÉTODO 1: IMPUTACIÓN POR MEDIA/MEDIANA")
print("-"*80)
print("""
📚 Explicación:
   Este método reemplaza los valores faltantes con la media (promedio) o mediana
   de cada columna. Es simple y rápido, pero no considera las relaciones entre
   variables.
   
   - Media: Buena para distribuciones normales
   - Mediana: Más robusta ante valores atípicos
""")

imputer_mean = SimpleImputer(strategy='mean')
df_imputed_mean = pd.DataFrame(
    imputer_mean.fit_transform(df_numeric),
    columns=df_numeric.columns
)
print("✓ Imputación por media completada")

# ----------------------------------------------------------------------------
# MÉTODO 2: IMPUTACIÓN POR KNN (K-Nearest Neighbors)
# ----------------------------------------------------------------------------
print("\n" + "-"*80)
print("MÉTODO 2: IMPUTACIÓN POR KNN (K-NEAREST NEIGHBORS)")
print("-"*80)
print("""
📚 Explicación:
   KNN imputa valores faltantes usando los 'k' vecinos más cercanos. Encuentra
   filas similares (basado en otras características) y usa sus valores para
   estimar los faltantes.
   
   Ventajas:
   - Considera relaciones entre variables
   - Más preciso que la media simple
   
   Parámetro: k=5 vecinos
""")

imputer_knn = KNNImputer(n_neighbors=5)
df_imputed_knn = pd.DataFrame(
    imputer_knn.fit_transform(df_numeric),
    columns=df_numeric.columns
)
print("✓ Imputación por KNN completada")

# ----------------------------------------------------------------------------
# MÉTODO 3: IMPUTACIÓN ITERATIVA (MICE - Multivariate Imputation by Chained Equations)
# ----------------------------------------------------------------------------
print("\n" + "-"*80)
print("MÉTODO 3: IMPUTACIÓN ITERATIVA MICE")
print("-"*80)
print("""
📚 Explicación:
   MICE (Multivariate Imputation by Chained Equations) es un método sofisticado
   que imputa iterativamente cada variable con valores faltantes usando las demás
   variables como predictores.
   
   Proceso:
   1. Inicia con imputación simple
   2. Para cada variable, ajusta un modelo usando las demás
   3. Repite hasta convergencia
   
   Ventajas:
   - Considera relaciones multivariadas
   - Más preciso para datos complejos
""")

imputer_iterative = IterativeImputer(random_state=42, max_iter=10)
df_imputed_iterative = pd.DataFrame(
    imputer_iterative.fit_transform(df_numeric),
    columns=df_numeric.columns
)
print("✓ Imputación iterativa (MICE) completada")

# ============================================================================
# 3. EVALUACIÓN DE LAS IMPUTACIONES
# ============================================================================
print("\n" + "="*80)
print("3. EVALUACIÓN DE LAS IMPUTACIONES")
print("="*80)

print("""
📚 Estrategia de evaluación:
   Como no conocemos los valores reales faltantes, usaremos dos enfoques:
   
   1. Validación cruzada: Eliminar datos completos aleatoriamente y ver qué
      tan bien cada método los recupera
   2. Análisis de distribuciones: Comparar distribuciones antes y después
      de la imputación
""")

# Evaluación en datos completos (validación cruzada)
print("\n" + "-"*60)
print("EVALUACIÓN 1: Validación Cruzada en Datos Completos")
print("-"*60)

if len(df_complete) > 100:
    # Tomar una muestra de datos completos
    sample_size = min(500, len(df_complete))
    df_test = df_complete.sample(n=sample_size, random_state=42).copy()
    
    # Crear valores faltantes artificiales (20%)
    df_test_missing = df_test.copy()
    np.random.seed(42)
    
    for col in df_test_missing.columns:
        missing_indices = np.random.choice(df_test_missing.index, 
                                          size=int(0.2 * len(df_test_missing)), 
                                          replace=False)
        df_test_missing.loc[missing_indices, col] = np.nan
    
    # Aplicar los tres métodos
    test_imputed_mean = pd.DataFrame(
        SimpleImputer(strategy='mean').fit_transform(df_test_missing),
        columns=df_test_missing.columns,
        index=df_test_missing.index
    )
    
    test_imputed_knn = pd.DataFrame(
        KNNImputer(n_neighbors=5).fit_transform(df_test_missing),
        columns=df_test_missing.columns,
        index=df_test_missing.index
    )
    
    test_imputed_iterative = pd.DataFrame(
        IterativeImputer(random_state=42, max_iter=10).fit_transform(df_test_missing),
        columns=df_test_missing.columns,
        index=df_test_missing.index
    )
    
    # Calcular métricas
    print("\n📊 Métricas de Error (valores más bajos = mejor):\n")
    
    # Crear máscara de valores que fueron artificialmente eliminados
    mask_test = df_test_missing.isnull()
    
    resultados_evaluacion = []
    
    for col in df_test.columns:
        if mask_test[col].sum() > 0:
            mask_col = mask_test[col]
            valores_reales = df_test.loc[mask_col, col]
            
            # Errores para cada método
            mae_mean = mean_absolute_error(valores_reales, test_imputed_mean.loc[mask_col, col])
            mae_knn = mean_absolute_error(valores_reales, test_imputed_knn.loc[mask_col, col])
            mae_iterative = mean_absolute_error(valores_reales, test_imputed_iterative.loc[mask_col, col])
            
            rmse_mean = np.sqrt(mean_squared_error(valores_reales, test_imputed_mean.loc[mask_col, col]))
            rmse_knn = np.sqrt(mean_squared_error(valores_reales, test_imputed_knn.loc[mask_col, col]))
            rmse_iterative = np.sqrt(mean_squared_error(valores_reales, test_imputed_iterative.loc[mask_col, col]))
            
            resultados_evaluacion.append({
                'Variable': col,
                'MAE_Media': mae_mean,
                'MAE_KNN': mae_knn,
                'MAE_MICE': mae_iterative,
                'RMSE_Media': rmse_mean,
                'RMSE_KNN': rmse_knn,
                'RMSE_MICE': rmse_iterative
            })
    
    df_eval = pd.DataFrame(resultados_evaluacion)
    print(df_eval.to_string(index=False))
    
    # Resumen de rendimiento
    print("\n🏆 RESUMEN DE RENDIMIENTO (MAE promedio):")
    print("-"*60)
    mae_promedio_mean = df_eval['MAE_Media'].mean()
    mae_promedio_knn = df_eval['MAE_KNN'].mean()
    mae_promedio_mice = df_eval['MAE_MICE'].mean()
    
    print(f"   Media/Mediana: {mae_promedio_mean:.4f}")
    print(f"   KNN:           {mae_promedio_knn:.4f}")
    print(f"   MICE:          {mae_promedio_mice:.4f}")
    
    mejor_metodo = min([
        ('Media/Mediana', mae_promedio_mean),
        ('KNN', mae_promedio_knn),
        ('MICE', mae_promedio_mice)
    ], key=lambda x: x[1])
    
    print(f"\n   ⭐ Mejor método: {mejor_metodo[0]} (MAE = {mejor_metodo[1]:.4f})")
else:
    print("⚠️ No hay suficientes datos completos para validación cruzada")

# Evaluación 2: Comparación de distribuciones
print("\n" + "-"*60)
print("EVALUACIÓN 2: Análisis de Distribuciones")
print("-"*60)

# Crear gráficas comparativas
fig, axes = plt.subplots(2, 4, figsize=(20, 10))
fig.suptitle('Comparación de Distribuciones: Original vs Imputado', fontsize=16, fontweight='bold')

for idx, col in enumerate(columnas_numericas[:8]):  # Primeras 8 columnas
    ax = axes[idx // 4, idx % 4]
    
    # Datos originales (sin valores faltantes)
    data_original = df_numeric[col].dropna()
    
    ax.hist(data_original, bins=30, alpha=0.3, label='Original (sin NaN)', color='blue', density=True)
    ax.hist(df_imputed_mean[col], bins=30, alpha=0.3, label='Media', color='red', density=True)
    ax.hist(df_imputed_knn[col], bins=30, alpha=0.3, label='KNN', color='green', density=True)
    ax.hist(df_imputed_iterative[col], bins=30, alpha=0.3, label='MICE', color='orange', density=True)
    
    ax.set_title(col, fontsize=10, fontweight='bold')
    ax.set_xlabel('Valor')
    ax.set_ylabel('Densidad')
    ax.legend(fontsize=8)
    ax.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('2_comparacion_distribuciones.png', dpi=300, bbox_inches='tight')
print("\n✓ Gráfica guardada: 2_comparacion_distribuciones.png")
plt.close()

# ============================================================================
# 4. NORMALIZACIÓN DE DATOS
# ============================================================================
print("\n" + "="*80)
print("4. NORMALIZACIÓN DE DATOS")
print("="*80)

# Usaremos los datos imputados con el mejor método (o KNN como ejemplo)
df_para_normalizar = df_imputed_knn.copy()

# ----------------------------------------------------------------------------
# MÉTODO 1: NORMALIZACIÓN MIN-MAX
# ----------------------------------------------------------------------------
print("\n" + "-"*80)
print("MÉTODO 1: NORMALIZACIÓN MIN-MAX")
print("-"*80)
print("""
📚 Explicación:
   La normalización Min-Max escala los datos a un rango específico [0, 1].
   
   Fórmula: X_norm = (X - X_min) / (X_max - X_min)
   
   Características:
   - Mantiene la forma de la distribución original
   - Todos los valores quedan entre 0 y 1
   - Sensible a valores atípicos (outliers)
   
   Uso recomendado:
   - Cuando se necesita un rango específico
   - Redes neuronales
   - Algoritmos que requieren datos en [0,1]
   - Cuando los datos no tienen outliers extremos
""")

scaler_minmax = MinMaxScaler()
df_normalized_minmax = pd.DataFrame(
    scaler_minmax.fit_transform(df_para_normalizar),
    columns=df_para_normalizar.columns
)

print("\n✓ Normalización Min-Max completada")
print("\n📊 Ejemplo de transformación (primera columna):")
print(f"   Rango original: [{df_para_normalizar.iloc[:, 0].min():.2f}, {df_para_normalizar.iloc[:, 0].max():.2f}]")
print(f"   Rango normalizado: [{df_normalized_minmax.iloc[:, 0].min():.2f}, {df_normalized_minmax.iloc[:, 0].max():.2f}]")

# ----------------------------------------------------------------------------
# MÉTODO 2: ESTANDARIZACIÓN Z-SCORE
# ----------------------------------------------------------------------------
print("\n" + "-"*80)
print("MÉTODO 2: ESTANDARIZACIÓN Z-SCORE (STANDARDIZATION)")
print("-"*80)
print("""
📚 Explicación:
   La estandarización Z-score transforma los datos para tener media 0 y
   desviación estándar 1.
   
   Fórmula: X_std = (X - μ) / σ
   donde μ = media, σ = desviación estándar
   
   Características:
   - Centrada en cero
   - No tiene rango fijo (puede tener valores negativos)
   - Menos sensible a outliers que Min-Max
   - La mayoría de valores están entre -3 y 3
   
   Uso recomendado:
   - Machine Learning en general (SVM, KNN, regresión)
   - Cuando los datos tienen distribución aproximadamente normal
   - Cuando hay outliers
   - Para comparar variables con diferentes unidades
""")

scaler_standard = StandardScaler()
df_standardized = pd.DataFrame(
    scaler_standard.fit_transform(df_para_normalizar),
    columns=df_para_normalizar.columns
)

print("\n✓ Estandarización Z-score completada")
print("\n📊 Ejemplo de transformación (primera columna):")
print(f"   Media original: {df_para_normalizar.iloc[:, 0].mean():.2f}")
print(f"   Media estandarizada: {df_standardized.iloc[:, 0].mean():.2f}")
print(f"   Desv. Std. original: {df_para_normalizar.iloc[:, 0].std():.2f}")
print(f"   Desv. Std. estandarizada: {df_standardized.iloc[:, 0].std():.2f}")

# Comparación visual de ambos métodos
print("\n" + "-"*80)
print("COMPARACIÓN VISUAL DE MÉTODOS DE NORMALIZACIÓN")
print("-"*80)

fig, axes = plt.subplots(3, 3, figsize=(18, 15))
fig.suptitle('Comparación: Datos Originales vs Min-Max vs Z-Score', fontsize=16, fontweight='bold')

for idx, col in enumerate(columnas_numericas[:9]):  # Primeras 9 columnas
    ax = axes[idx // 3, idx % 3]
    
    ax.hist(df_para_normalizar[col], bins=30, alpha=0.4, label='Original', color='blue', density=True)
    ax.hist(df_normalized_minmax[col], bins=30, alpha=0.4, label='Min-Max [0,1]', color='red', density=True)
    ax.hist(df_standardized[col], bins=30, alpha=0.4, label='Z-Score', color='green', density=True)
    
    ax.set_title(col, fontsize=10, fontweight='bold')
    ax.set_xlabel('Valor')
    ax.set_ylabel('Densidad')
    ax.legend(fontsize=8)
    ax.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig('3_comparacion_normalizacion.png', dpi=300, bbox_inches='tight')
print("\n✓ Gráfica guardada: 3_comparacion_normalizacion.png")
plt.close()

# Tabla comparativa
print("\n📊 TABLA COMPARATIVA DE MÉTODOS DE NORMALIZACIÓN:")
print("-"*80)

comparacion = pd.DataFrame({
    'Característica': [
        'Rango de salida',
        'Media resultante',
        'Sensibilidad a outliers',
        'Mantiene distribución',
        'Uso principal'
    ],
    'Min-Max': [
        '[0, 1]',
        'Variable',
        'Alta',
        'Sí',
        'Redes neuronales, imágenes'
    ],
    'Z-Score': [
        'Sin límite fijo',
        '0',
        'Baja',
        'Sí',
        'ML general, comparaciones'
    ]
})

print(comparacion.to_string(index=False))

# ============================================================================
# 5. GUARDAR RESULTADOS
# ============================================================================
print("\n" + "="*80)
print("5. GUARDANDO RESULTADOS")
print("="*80)

# Guardar datasets procesados
df_imputed_mean.to_csv('datos_imputados_media.csv', index=False)
print("✓ Guardado: datos_imputados_media.csv")

df_imputed_knn.to_csv('datos_imputados_knn.csv', index=False)
print("✓ Guardado: datos_imputados_knn.csv")

df_imputed_iterative.to_csv('datos_imputados_mice.csv', index=False)
print("✓ Guardado: datos_imputados_mice.csv")

df_normalized_minmax.to_csv('datos_normalizados_minmax.csv', index=False)
print("✓ Guardado: datos_normalizados_minmax.csv")

df_standardized.to_csv('datos_estandarizados_zscore.csv', index=False)
print("✓ Guardado: datos_estandarizados_zscore.csv")

# ============================================================================
# RESUMEN FINAL
# ============================================================================
print("\n" + "="*80)
print("RESUMEN FINAL DEL PROYECTO")
print("="*80)

print("""
✅ TAREAS COMPLETADAS:

1️⃣ ANÁLISIS EXPLORATORIO
   - Carga de datos exitosa
   - Identificación de valores faltantes
   - Estadísticas descriptivas
   - Visualización de datos faltantes

2️⃣ MÉTODOS DE IMPUTACIÓN IMPLEMENTADOS
   ⚙️ Media/Mediana: Simple, rápido, para datos con distribución normal
   ⚙️ KNN: Considera vecinos cercanos, mejor para relaciones entre variables
   ⚙️ MICE: Método iterativo avanzado, mejor para datos complejos

3️⃣ EVALUACIÓN DE IMPUTACIONES
   - Validación cruzada con datos completos
   - Cálculo de métricas MAE y RMSE
   - Comparación de distribuciones

4️⃣ MÉTODOS DE NORMALIZACIÓN
   ⚙️ Min-Max: Escala a [0,1], ideal para redes neuronales
   ⚙️ Z-Score: Media=0 y Std=1, ideal para ML general

📁 ARCHIVOS GENERADOS:
   - 1_valores_faltantes.png
   - 2_comparacion_distribuciones.png
   - 3_comparacion_normalizacion.png
   - datos_imputados_media.csv
   - datos_imputados_knn.csv
   - datos_imputados_mice.csv
   - datos_normalizados_minmax.csv
   - datos_estandarizados_zscore.csv

💡 RECOMENDACIONES:
   - Para este tipo de datos ambientales, KNN o MICE son preferibles
   - Si los datos tienen distribución normal, usa Z-Score
   - Si necesitas valores en [0,1], usa Min-Max
   - Revisa las gráficas para validar los resultados
""")

print("\n" + "="*80)
print("🎉 ¡PROYECTO COMPLETADO EXITOSAMENTE!")
print("="*80)
