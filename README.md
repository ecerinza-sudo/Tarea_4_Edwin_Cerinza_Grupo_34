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

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# 1. Asegurar limpieza de columnas y ordenar cronológicamente
df.columns = df.columns.str.strip()
df_temporal = df.sort_values(by='Year')

# 2. Configurar el estilo visual del gráfico
plt.figure(figsize=(12, 6))
sns.set_theme(style="whitegrid")

# 3. Crear el gráfico de líneas con tendencias segmentadas
sns.lineplot(
    data=df_temporal, 
    x='Year', 
    y='Life expectancy', 
    hue='Status', 
    style='Status',
    markers=True, 
    dashes=False,
    palette={'Developed': '#2ecc71', 'Developing': '#e74c3c'}, # Verde para desarrollados, rojo en desarrollo
    linewidth=2.5
)

# 4. Personalizar etiquetas, títulos y ejes
plt.title('📈 Evolución Temporal de la Esperanza de Vida Global (2000 - 2015)', fontsize=14, fontweight='bold', pad=15)
plt.xlabel('Año de Registro', fontsize=12)
plt.ylabel('Esperanza de Vida Promedio (Años)', fontsize=12)
plt.xticks(range(2000, 2016, 1)) # Asegura que se muestren todos los años en el eje X

plt.legend(title='Estatus del País', frameon=True, facecolor='white', edgecolor='none')
plt.tight_layout()
plt.show()

plt.figure(figsize=(8, 5))
ax = sns.countplot(data=df, x='Status', palette='viridis')
plt.title('Frecuencia de Registros por Estado de Desarrollo del País', fontsize=13, fontweight='bold')
plt.xlabel('Estado de Desarrollo (Status)', fontsize=11)
plt.ylabel('Cantidad de Observaciones (Frecuencia)', fontsize=11)

for p in ax.patches:
    ax.annotate(f'{int(p.get_height())}', (p.get_x() + p.get_width() / 2., p.get_height()),
                ha='center', va='bottom', fontsize=10, fontweight='bold')

plt.figure(figsize=(8, 5))
sns.boxplot(data=df, x='Adult Mortality', color='coral')
plt.title('Distribución y Detección de Outliers en Mortalidad Adulta', fontsize=13, fontweight='bold')
plt.xlabel('Mortalidad Adulta (probabilidad de morir entre 15 y 60 años por cada 1000 hab.)', fontsize=11)
plt.show()

conteo_cat = df['categoria_esperanza_vida'].value_counts()

plt.figure(figsize=(7, 7))
plt.pie(conteo_cat, labels=conteo_cat.index, autopct='%1.1f%%', startangle=140,
        colors=sns.color_palette('pastel'), wedgeprops={'edgecolor': 'white', 'linewidth': 1.5})
plt.title('Proporción de Países por Categoría de Esperanza de Vida (Cuartiles)', fontsize=13, fontweight='bold')
plt.legend(title='Categorías', loc='upper right')
plt.show()
