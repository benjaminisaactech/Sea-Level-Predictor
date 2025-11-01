import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # 1. Lectura simple del archivo
    df = pd.read_csv("epa-sea-level.csv")

    # 2. Crear gráfico de dispersión
    fig, ax = plt.subplots(figsize=(16, 9))
    ax.scatter(df["Year"], df["CSIRO Adjusted Sea Level"], label='Data')

    # 3. Primera línea de mejor ajuste (Datos completos)
    res1 = linregress(df["Year"], df["CSIRO Adjusted Sea Level"])

    # 4. Rango correcto (se detiene en 2049)
    x_pred1 = pd.Series(range(int(df["Year"].min()), 2050))
    y_pred1 = res1.slope * x_pred1 + res1.intercept

    ax.plot(x_pred1, y_pred1, 'r', label='Best Fit (All Data)')

    # 5. Segunda línea de mejor ajuste (Desde 2000)
    df_recent = df[df["Year"] >= 2000]
    res2 = linregress(df_recent["Year"], df_recent["CSIRO Adjusted Sea Level"])

    # 6. Rango correcto (se detiene en 2049)
    x_pred2 = pd.Series(range(2000, 2050))
    y_pred2 = res2.slope * x_pred2 + res2.intercept

    ax.plot(x_pred2, y_pred2, 'g', label='Best Fit (Since 2000)')

    # 7. Etiquetas y título
    ax.set_title("Rise in Sea Level")
    ax.set_xlabel("Year")
    ax.set_ylabel("Sea Level (inches)")
    ax.legend()

    # 8. Guardar gráfico
    plt.savefig('sea_level_plot.png')
    return plt.gca()