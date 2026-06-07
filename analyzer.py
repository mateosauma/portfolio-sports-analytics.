import pandas as pd
import datetime

# 1. Simulamos los datos de una semana de entrenamiento de alta intensidad
data = {
    'Fecha': [datetime.date(2026, 6, 1) + datetime.timedelta(days=i) for i in range(7)],
    'Type_of training': ['Cardio', 'Strength', 'Flexibility', 'Cardio', 'Strength', 'Flexibility', 'Rest'],
    'Duration (minutes)': [30, 45, 20, 30, 45, 20, 0],
    'Heart Rate (bpm)': [120, 130, 110, 125, 135, 115, 70],
    'Fatigue Level (1-10)': [3, 5, 2, 4, 6, 3, 1]
}

# 2. Convertimos los datos a un DataFrame de Pandas (el estándar de la industria)
df = pd.DataFrame(data)
print(df)
print('\n' + '='*40 + '\n')

# 3. Empezamos a analizar: Filtramos solo los días de actividad real
active_days = df[df['Duration (minutes)'] > 0]

# 4. Calculamos métricas clave usando lógica de programación
total_duration = active_days['Duration (minutes)'].sum()
average_heart_rate = active_days['Heart Rate (bpm)'].mean()
average_fatigue = active_days['Fatigue Level (1-10)'].max()

# 5. Mostramos el reporte analítico por consola:
print(f"Total Duration of Training: {total_duration} minutes")
print(f"Average Heart Rate: {average_heart_rate:.2f} bpm")
print(f"Maximum Fatigue Level: {average_fatigue}/10")

# 6. Identificamos los días de zona roja (Alta intensidad: RC > 160)
red_zone_days = df[df['Heart Rate (bpm)'] > 160]
print(f"\nDays in Red Zone (Heart Rate > 160 bpm):")
if not red_zone_days.empty:
    print(red_zone_days[['Fecha', 'Type_of training', 'Heart Rate (bpm)']])
else:
    print("No days in red zone.")

import matplotlib.pyplot as plt
# 7. GENERACIÓN DEL GRÁFICO PROFESIONAL PARA EL PORTFOLIO

# Creamos una figura y un eje principal
fig, ax1 = plt.subplots(figsize=(10, 6))

# Título del gráfico
plt.title('Training Analysis: Heart Rate and Fatigue Level Over Time', fontsize=14, fontweight='bold', pad = 15)

# Graficamos el Ritmo Cardíaco en el eje izquierdo (Línea Azul)
color_rc = '#1f77b4'
ax1.set_xlabel('Fecha', fontweight='bold',labelpad=10)
ax1.set_ylabel('Heart Rate (bpm)', color=color_rc, fontweight='bold')
linea1 = ax1.plot(df['Fecha'], df['Heart Rate (bpm)'], color=color_rc, marker='o', label='Heart Rate (bpm)')
ax1.tick_params(axis='y', labelcolor=color_rc)
ax1.grid(True, linestyle='--', alpha=0.5)

# Creamos un segundo eje que comparte el mismo eje X para la Fatiga (Barras Rojas)
ax2 = ax1.twinx()
color_fatigue = '#d62728'
ax2.set_ylabel('Fatigue Level (1-10)', color=color_fatigue, fontweight='bold')

# Usamos alpha=0.3 para que las barras sean un poco transparentes y no tapen la línea
barras = ax2.bar(df['Fecha'], df['Fatigue Level (1-10)'], color=color_fatigue, alpha=0.3, width=0.4, label='Fatigue Level (1-10)')
ax2.tick_params(axis='y', labelcolor=color_fatigue)
ax2.set_ylim(0, 10)  # Limitar el eje Y de fatiga a 10

# Rotamos las fechas para que se lean bien
fig.autofmt_xdate()
# Guardamos el gráfico automáticamente como una imagen PNG de alta calidad
plt.savefig('training_analysis.png', dpi=300, bbox_inches='tight')
print("\nGráfico guardado como 'training_analysis.png' con alta calidad")
# Mostramos el gráfico
plt.show()