# Fase 5 - Evaluación Final POA
# Curso: Fundamentos de Programación
# Problema 3: Control de inventario y reabastecimiento

def calcular_cantidad_pedir(stock_actual, stock_minimo):
    """
    Calcula la cantidad que se debe solicitar para alcanzar
    el stock mínimo requerido.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    return 0


def generar_informe(inventario):
    """Recorre la matriz y muestra la cantidad a solicitar por artículo."""
    print("\n========== INFORME DE REABASTECIMIENTO ==========")
    print(f"{'Código':<10}{'Artículo':<22}{'Stock actual':<15}{'Stock mínimo':<15}{'Cantidad a pedir':<16}")
    print("-" * 78)

    for articulo in inventario:
        codigo, nombre, stock_actual, stock_minimo = articulo
        cantidad_pedir = calcular_cantidad_pedir(stock_actual, stock_minimo)

        print(f"{codigo:<10}{nombre:<22}{stock_actual:<15}{stock_minimo:<15}{cantidad_pedir:<16}")

    print("-" * 78)
    print("Nota: cuando la cantidad a pedir es cero, el artículo no requiere reabastecimiento.")


def main():
    # Matriz: [código, nombre, stock actual, stock mínimo requerido]
    inventario = [
        ["A001", "Teclado", 8, 15],
        ["A002", "Mouse", 25, 20],
        ["A003", "Monitor", 4, 10],
        ["A004", "Cable HDMI", 12, 12],
        ["A005", "Memoria USB", 3, 18],
        ["A006", "Audífonos", 9, 14]
    ]

    generar_informe(inventario)


if __name__ == "__main__":
    main()
py problema3_inventario.py
