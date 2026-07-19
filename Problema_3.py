#Función para determinar la cantidad exacta a pedir para un artículo.
def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo: # Condicional 
        return stock_minimo - stock_actual
    else:
        return 0
    
    
    
    
# Matriz para los artículos: [Código Artículo, Nombre, Stock Actual, Stock Mínimo Requerido]
inventario = [
    ["A001", "Lapicero", 2, 5],
    ["A002", "Cuaderno", 10, 8],
    ["A003", "Borrador", 0, 4],
    ["A004", "Regla", 3, 3],
    ["A005", "Marcador", 1, 6],
    ["A006", "Colores", 15, 7],
    ["A007", "Sacapuntas", 10, 5],
    ["A008", "Compás", 3, 4],
    ["A009", "Tijeras", 3, 6],
    ["A010", "Bisturí", 5, 8]
]

# Crear lista de pedidos
for codigo, nombre, stock, minimo in inventario:
    pedido = calcular_pedido(stock, minimo)
    print(f"{nombre}: pedir {pedido}")