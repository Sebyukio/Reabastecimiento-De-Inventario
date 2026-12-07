# Pedidos de cada inventario
inventario = [
    ["A001", "Teclado", 5, 10],
    ["A002", "Mouse", 15, 10],
    ["A003", "Monitor", 3, 8],
    ["A004", "Audifonos", 10, 10],
    ["A005", "Memoria USB", 2, 20]
]


# Funcion para calcular la cantidad a solicitar de cada producto
def calcular_pedido(stock_actual, stock_minimo):
    """Calcula la cantidad necesaria para reabastecer."""

    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


# Procedimiento para mostrar los resultados
def mostrar_informe(inventario):
    """Recorre el inventario y muestra las cantidades a pedir."""

    print("=" * 55)
    print("SISTEMA DE REABASTECIMIENTO DE INVENTARIO")
    print("=" * 55)

    print(f"{'Articulo':<25}{'Cantidad a pedir':>20}")
    print("-" * 55)

    for articulo in inventario:

        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]

        cantidad_pedir = calcular_pedido(
            stock_actual, stock_minimo
        )

        print(f"{nombre:<25}{cantidad_pedir:>20}")

    print("=" * 55)


# Ejecucion del programa
mostrar_informe(inventario)