# ==============================================
# PROBLEMA 3: GESTIÓN DE INVENTARIO Y REABASTECIMIENTO
# ==============================================

# --------------------------
# MATRIZ DE DATOS (REQUISITO: mínimo 5 artículos)
# Estructura: [Código Artículo, Nombre, Stock Actual, Stock Mínimo Requerido]
# --------------------------
inventario = [
    ["ART001", "Cuadernos de 100 hojas", 45, 50],
    ["ART002", "Lápices negros HB", 22, 30],
    ["ART003", "Borradores de nata", 60, 25],
    ["ART004", "Marcadores permanentes", 12, 15],
    ["ART005", "Reglas de 30 cm", 35, 20],
    ["ART006", "Sacapuntas metálicos", 8, 10]  # Artículo adicional
]

# --------------------------
# MÓDULO / FUNCIÓN (REQUISITO)
# Determina cuánto se debe pedir según la lógica de negocio
# --------------------------
def calcular_cantidad_pedir(stock_actual, stock_minimo):
    # LÓGICA DE NEGOCIO
    if stock_actual < stock_minimo:
        # Si hay menos de lo necesario: pedir la diferencia
        return stock_minimo - stock_actual
    else:
        # Si hay suficiente o más: no pedir nada (0)
        return 0

# --------------------------
# SALIDA / REPORTE (REQUISITO)
# Muestra nombre del artículo y cantidad a solicitar
# --------------------------
print("===== LISTA DE PEDIDOS DE REABASTECIMIENTO =====")
for articulo in inventario:
    # Desempaquetado de datos
    codigo, nombre, actual, minimo = articulo
    
    # Llamado a la función
    cantidad = calcular_cantidad_pedir(actual, minimo)
    
    # Impresión de resultados
    print(f"Artículo: {nombre} | Cantidad a solicitar: {cantidad} unidades")