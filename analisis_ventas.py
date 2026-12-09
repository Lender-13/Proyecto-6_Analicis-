import csv
import os
import sys

from prettytable import PrettyTable

ARCHIVO_CSV = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ventas.csv")
COLUMNAS = ["id_venta", "producto", "categoria", "precio", "cantidad"]
MONEDA = "RD$"


def leer_ventas(ruta):
    ventas = []

    with open(ruta, mode="r", encoding="utf-8-sig", newline="") as archivo:
        lector = csv.DictReader(archivo)

        if lector.fieldnames is None or any(c not in lector.fieldnames for c in COLUMNAS):
            raise ValueError("El CSV debe tener las columnas: " + ", ".join(COLUMNAS))

        for numero_fila, fila in enumerate(lector, start=2):
            try:
                venta = {
                    "id_venta": int(fila["id_venta"]),
                    "producto": fila["producto"].strip(),
                    "categoria": fila["categoria"].strip(),
                    "precio": float(fila["precio"]),
                    "cantidad": int(fila["cantidad"]),
                }
            except (ValueError, TypeError, AttributeError):
                print(f"Aviso: se omitió la fila {numero_fila} por datos inválidos.")
                continue
            ventas.append(venta)

    return ventas


def mostrar_tabla(ventas):
    tabla = PrettyTable()
    tabla.field_names = ["ID", "Producto", "Categoría", "Precio", "Cantidad", "Subtotal"]
    tabla.align["ID"] = "r"
    tabla.align["Producto"] = "l"
    tabla.align["Categoría"] = "l"
    tabla.align["Precio"] = "r"
    tabla.align["Cantidad"] = "r"
    tabla.align["Subtotal"] = "r"

    for v in ventas:
        subtotal = v["precio"] * v["cantidad"]
        tabla.add_row([
            v["id_venta"],
            v["producto"],
            v["categoria"],
            f"{v['precio']:,.2f}",
            v["cantidad"],
            f"{subtotal:,.2f}",
        ])

    print("\nREGISTRO DE VENTAS")
    print(tabla)


def calcular_estadisticas(ventas):
    total_ventas = 0
    total_unidades = 0
    monto_total = 0.0
    suma_precios = 0.0
    precios = []

    for v in ventas:
        total_ventas += 1
        total_unidades += v["cantidad"]
        monto_total += v["precio"] * v["cantidad"]
        suma_precios += v["precio"]
        precios.append(v["precio"])

    precio_promedio = suma_precios / total_ventas
    precio_minimo = min(precios)
    precio_maximo = max(precios)

    producto_minimo = ""
    producto_maximo = ""
    for v in ventas:
        if v["precio"] == precio_minimo and producto_minimo == "":
            producto_minimo = v["producto"]
        if v["precio"] == precio_maximo and producto_maximo == "":
            producto_maximo = v["producto"]

    return {
        "total_ventas": total_ventas,
        "total_unidades": total_unidades,
        "monto_total": monto_total,
        "precio_promedio": precio_promedio,
        "precio_minimo": precio_minimo,
        "producto_minimo": producto_minimo,
        "precio_maximo": precio_maximo,
        "producto_maximo": producto_maximo,
    }


def mostrar_resumen(r):
    resumen = PrettyTable()
    resumen.field_names = ["Indicador", "Resultado"]
    resumen.align["Indicador"] = "l"
    resumen.align["Resultado"] = "r"

    resumen.add_row(["Cantidad total de ventas registradas", f"{r['total_ventas']:,}"])
    resumen.add_row(["Total de unidades vendidas", f"{r['total_unidades']:,}"])
    resumen.add_row(["Monto total de las ventas", f"{MONEDA} {r['monto_total']:,.2f}"])
    resumen.add_row(["Precio promedio de los productos", f"{MONEDA} {r['precio_promedio']:,.2f}"])
    resumen.add_row([f"Precio mínimo ({r['producto_minimo']})", f"{MONEDA} {r['precio_minimo']:,.2f}"])
    resumen.add_row([f"Precio máximo ({r['producto_maximo']})", f"{MONEDA} {r['precio_maximo']:,.2f}"])

    print("\nRESUMEN DE VENTAS")
    print(resumen)


def main():
    try:
        ventas = leer_ventas(ARCHIVO_CSV)
    except FileNotFoundError:
        print(f"Error: no se encontró el archivo {ARCHIVO_CSV}")
        sys.exit(1)
    except ValueError as error:
        print(f"Error: {error}")
        sys.exit(1)

    if not ventas:
        print("El archivo no contiene ventas para analizar.")
        return

    mostrar_tabla(ventas)
    resultados = calcular_estadisticas(ventas)
    mostrar_resumen(resultados)


if __name__ == "__main__":
    main()
