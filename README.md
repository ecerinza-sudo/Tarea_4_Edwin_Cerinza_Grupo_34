[notebook263d66b59b.ipynb](https://github.com/user-attachments/files/35824429/notebook263d66b59b.ipynb)
# Tarea_4_Edwin_Cerinza_Grupo_34
Tarea 4 Dashboard interactivo
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Asegurar la limpieza de columnas y seleccionar variables relevantes
df.columns = df.columns.str.strip()
columnas_numericas = df.select_dtypes(include=[np.number]).columns.drop('Year', errors='ignore')

# 2. Calcular la matriz de correlación de Pearson
matriz_corr = df[columnas_numericas].corr(method='pearson')

# 3. Extraer e identificar las variables con mayor correlación con la Esperanza de Vida
print("====== 📊 TABLA: CORRELACIÓN CON LA ESPERANZA DE VIDA ======")
tabla_corr = matriz_corr['Life expectancy'].sort_values(ascending=False).to_frame()
tabla_corr.columns = ['Coeficiente de Pearson (r)']
display(tabla_corr.round(3))

# 4. Visualizar con sns.heatmap destacando asociaciones fuertes
plt.figure(figsize=(16, 12))

# Crear una máscara para ocultar la mitad superior y evitar duplicidad visual
mask = np.triu(np.ones_like(matriz_corr, dtype=bool))

sns.heatmap(
    matriz_corr, 
    mask=mask,
    annot=True,          # Muestra los coeficientes numéricos
    fmt=".2f",           # Redondea a 2 decimales
    cmap="coolwarm",     # Escala de colores (Rojo = Positivo, Azul = Negativo)
    vmin=-1, vmax=1,     # Límites de la correlación de Pearson
    linewidths=0.5,      # Separación fina entre celdas
    cbar_kws={"shrink": .8}
)

plt.title("🔥 MAPA DE CALOR: ASOCIACIONES DE SALUD PÚBLICA (OMS)", fontsize=16, fontweight='bold', pad=20)
plt.tight_layout()
plt.show()
