import pandas as pd


def mostrar_inventario(lista):
    print("=== LISTA ===")
    for item in lista:
        print(item)


def trabajar_diccionario():
    print("\n=== DICCIONARIO ===")
    productos = {
        "nombre": "Norma",
        "precio": 20000.00,
        "cantidad": 30
    }

    print("Precio:", productos["precio"])

    productos["descripcion"] = "Colores"
    productos["descripcion"] = "Caja Colores"

    print("Descripción:", productos["descripcion"])
    print("Stock:", productos.get("stock", "No existe"))

    return productos


def analizar_dataframe():
    print("\n=== DATAFRAME ===")
    frutas = pd.read_csv("MOCK_DATA.csv")

    print("\nPrimeras filas:")
    print(frutas.head())

    print("\nColumnas:")
    print(frutas.columns)

    print("\nInformación general:")
    print(frutas.info())

    print("\nDescripción estadística:")
    print(frutas.describe())

    print("\nÚltimas filas:")
    print(frutas.tail())

    print("\nColumnas Precio y Cantidad:")
    precios_cant = frutas[["Precio", "Cantidad"]]
    print(precios_cant)

    print("\nConteo por fruta:")
    grupo_frutas = frutas.groupby("Frutas")["Cantidad"].count()
    print(grupo_frutas)

    print("\nFiltro por frutas específicas:")
    filtro_frutas = frutas[
        (frutas["Frutas"] == "Yams") |
        (frutas["Frutas"] == "Zucchini - Mini, Green")
    ]
    print(filtro_frutas)

    print("\nOperaciones agregadas en Cantidad:")
    print(frutas["Cantidad"].agg(["sum", "count", "max"]))

    print("\nFiltro cantidad = 100:")
    filtro_cantidad = frutas[frutas["Cantidad"] == 100]
    print(filtro_cantidad)


def main():
    print("=== PROYECTO PYTHON ===")

    # Lista
    inventario = ["Fresas", "Banano", "Uva"]
    mostrar_inventario(inventario)

    print("\nElemento en posición 1:", inventario[1])

    inventario.append("Mora")
    print("Después de append:", inventario)

    inventario.pop()
    print("Después de pop:", inventario)

    inventario.insert(0, "Mango")
    print("Después de insert:", inventario)

    inventario[1] = "Pera"
    print("Después de modificar posición 1:", inventario)

    # Serie de pandas
    print("\n=== SERIE ===")
    frutas_serie = pd.Series(["Fresas", "Uva", "Mora"])
    print(frutas_serie.head(2))
    print(frutas_serie.describe())
    print(frutas_serie.info())

    # Tupla
    print("\n=== TUPLA ===")
    numeros = (1, 2, 3)
    print(numeros)

    # Diccionario
    trabajar_diccionario()

    # DataFrame
    analizar_dataframe()


if __name__ == "__main__":
    main()