import random
from datetime import date, timedelta

import matplotlib.pyplot as plt
import pandas as pd

PRODUCTOS = ["Camiseta", "Pantalón", "Zapatos", "Gorra", "Chaqueta"]
PRECIOS = {"Camiseta": 15.0, "Pantalón": 30.0, "Zapatos": 45.0, "Gorra": 10.0, "Chaqueta": 60.0}


def generar_dataset(dias=30, semilla=42):
    random.seed(semilla)
    fecha_inicio = date.today() - timedelta(days=dias)
    filas = []
    for i in range(dias):
        fecha = fecha_inicio + timedelta(days=i)
        for _ in range(random.randint(1, 5)):
            producto = random.choice(PRODUCTOS)
            filas.append({
                "fecha": fecha,
                "producto": producto,
                "cantidad": random.randint(1, 10),
                "precio": PRECIOS[producto],
            })
    return pd.DataFrame(filas)


def analizar(df):
    df["total"] = df["cantidad"] * df["precio"]
    totales_por_producto = df.groupby("producto")["total"].sum().sort_values(ascending=False)
    print("Ventas totales por producto:")
    print(totales_por_producto)
    print(f"\nVenta total de la tienda: {totales_por_producto.sum():.2f}")
    return totales_por_producto


def graficar(totales_por_producto, archivo_salida="ventas_por_producto.png"):
    plt.figure(figsize=(8, 5))
    totales_por_producto.plot(kind="bar", color="steelblue")
    plt.title("Ventas totales por producto")
    plt.xlabel("Producto")
    plt.ylabel("Total vendido")
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(archivo_salida)
    print(f"\nGráfica guardada en: {archivo_salida}")
    plt.show()


if __name__ == "__main__":
    df = generar_dataset()
    totales = analizar(df)
    graficar(totales)
