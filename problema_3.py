"""
===============================================================================
UNAD - UNIVERSIDAD NACIONAL ABIERTA Y A DISTANCIA
ESCUELA DE CIENCIAS BÁSICAS, TECNOLOGÍA E INGENIERÍA (ECBTI)
PROGRAMA: INGENIERÍA DE SISTEMAS
CURSO: FUNDAMENTOS DE PROGRAMACIÓN (CÓDIGO 213022)
PROBLEMA SELECCIONADO: PROBLEMA 3 - REABASTECIMIENTO DE INVENTARIO
AUTORÍA PROPIA CON AYUDA DE GEMINI IA MEDIANTE SERIE DE INSTRUCCIONES
===============================================================================
"""

# Constantes para la gestión de índices de la matriz de inventario
INDICE_CODIGO = 0
INDICE_NOMBRE = 1
INDICE_STOCK_ACTUAL = 2
INDICE_STOCK_MINIMO = 3


def calcular_cantidad_pedir(stock_actual: int, stock_minimo: int) -> int:
    """
    Determina la cantidad exacta a pedir para un artículo según la regla de negocio.
    
    Regla de negocio:
    - Si stock_actual < stock_minimo -> Cantidad a pedir = stock_minimo - stock_actual
    - Si stock_actual >= stock_minimo -> Cantidad a pedir = 0
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def procesar_inventario(matriz_inventario: list) -> list:
    """
    Recorre la matriz de inventario y calcula las necesidades de reabastecimiento.
    """
    resultados = []
    for articulo in matriz_inventario:
        codigo = articulo[INDICE_CODIGO]
        nombre = articulo[INDICE_NOMBRE]
        stock_actual = articulo[INDICE_STOCK_ACTUAL]
        stock_minimo = articulo[INDICE_STOCK_MINIMO]
        
        # Invocación de la función modular de cálculo
        cantidad_pedir = calcular_cantidad_pedir(stock_actual, stock_minimo)
        
        # Clasificación del estado
        estado = "REABASTECER" if cantidad_pedir > 0 else "STOCK SUFICIENTE"
        
        resultados.append({
            "codigo": codigo,
            "nombre": nombre,
            "stock_actual": stock_actual,
            "stock_minimo": stock_minimo,
            "cantidad_pedir": cantidad_pedir,
            "estado": estado
        })
        
    return resultados


def mostrar_informe_inventario(matriz_inventario: list, resultados: list) -> None:
    """
    Muestra en la consola el reporte consolidado de reabastecimiento con formato limpio.
    """
    print("=========================================================================================================")
    print("                    SISTEMA DE CONTROL DE INVENTARIO Y REABASTECIMIENTO                             ")
    print("=========================================================================================================")
    print(f"{'Código':<8} | {'Artículo':<45} | {'Stock Act.':<10} | {'Stock Mín.':<10} | {'Pedir':<8} | {'Estado':<16}")
    print("-" * 105)
    
    total_articulos = len(resultados)
    articulos_reabastecer = 0
    total_unidades_pedir = 0
    
    for item in resultados:
        if item["cantidad_pedir"] > 0:
            articulos_reabastecer += 1
            total_unidades_pedir += item["cantidad_pedir"]
            
        print(f"{item['codigo']:<8} | {item['nombre']:<45} | {item['stock_actual']:<10} | {item['stock_minimo']:<10} | {item['cantidad_pedir']:<8} | {item['estado']:<16}")
        
    print("=" * 105)
    print("\n--- RESUMEN Y MÉTRICAS GLOBALES DEL INVENTARIO ---")
    print(f"• Total de artículos evaluados en catálogo:    {total_articulos}")
    print(f"• Artículos que requieren reabastecimiento:    {articulos_reabastecer}")
    print(f"• Artículos con stock suficiente (óptimo):     {total_articulos - articulos_reabastecer}")
    print(f"• Cantidad total de unidades a solicitar:      {total_unidades_pedir} unidades")
    print("=========================================================================================================\n")


def main() -> None:
    """
    Función principal que coordina el flujo de datos y el manejo de excepciones.
    """
    try:
        # Matriz con información de inventario (catálogo ampliado con nuevos artículos)
        # Formato: [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
        MATRIZ_INVENTARIO = [
            [101, "Teclado Mecánico RGB", 8, 15],
            [102, "Mouse Óptico Inalámbrico", 25, 20],
            [103, "Monitor Gamer 24 pulgadas", 3, 10],
            [104, "Auriculares Bluetooth", 12, 12],
            [105, "Memoria RAM 16GB DDR4", 5, 18],
            [106, "Disco Estado Sólido 1TB SSD", 2, 8],
            [107, "Multipuerto Hub USB Tipo C Dual RJ45", 10, 20],
            [108, "Impresora POS", 2, 5],
            [109, "Switch Plus 5 Puertos Base 100 - JAL - PS5", 5, 3],
            [110, "PC Portátil ThinkPad Pro 22", 3, 5]
        ]
        
        # Procesamiento modular
        resultados = procesar_inventario(MATRIZ_INVENTARIO)
        
        # Despliegue de salida
        mostrar_informe_inventario(MATRIZ_INVENTARIO, resultados)
        
    except TypeError as te:
        print(f"\n[ERROR DE TIPO DE DATO]: Se encontró un valor incompatible en la matriz. Detalle: {te}")
    except IndexError as ie:
        print(f"\n[ERROR DE ÍNDICE]: Formato de matriz incompleto. Detalle: {ie}")
    except Exception as e:
        print(f"\n[ERROR INESPERADO]: Ocurrió un fallo en la ejecución del programa: {e}")


if __name__ == "__main__":
    main()
