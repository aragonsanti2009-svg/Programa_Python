# ============================================================
# Fundamentos de Programacion - Codigo: 213022
# Fase 5 - Evaluacion Final POA
# Problema 2: Gestion de Precios de Menu con Promociones
# ============================================================
 
# ---------- CONSTANTES ----------
DESCUENTO = 0.15            # 15% de descuento
CATEGORIA_OBJETIVO = 'Platos Fuertes'
UMBRAL_PRECIO = 25000.0     # Precio minimo para aplicar descuento
 
# ---------- MATRIZ DEL MENU ----------
# Estructura: [Nombre del Producto, Categoria, Precio Base]
menu = [
    ['Bandeja Paisa',     'Platos Fuertes', 32000.0],
    ['Ajiaco Bogotano',   'Platos Fuertes', 22000.0],
    ['Sobrebarriga',      'Platos Fuertes', 28000.0],
    ['Limonada Natural',  'Bebidas',         8000.0],
    ['Arroz con Leche',   'Postres',         9000.0],
    ['Empanadas (x3)',    'Entradas',       12000.0],
]
 
# ---------- MODULO / FUNCION ----------
def calcular_precio_final(producto, categoria_objetivo, umbral):
    """
    Calcula el precio final de un producto.
    Aplica 15% de descuento si cumple categoria objetivo
    y precio base mayor al umbral definido.
 
    Parametros:
        producto (list)          : [nombre, categoria, precio_base]
        categoria_objetivo (str) : Categoria que recibe descuento
        umbral (float)           : Precio minimo para descuento
    Retorna:
        float: precio_final (con o sin descuento)
    """
    nombre      = producto[0]
    categoria   = producto[1]
    precio_base = producto[2]
 
    # Condicion: categoria objetivo Y precio mayor al umbral
    if categoria == categoria_objetivo and precio_base > umbral:
        precio_final = precio_base * (1 - DESCUENTO)
    else:
        precio_final = precio_base
 
    return precio_final
 
 
# ---------- PROGRAMA PRINCIPAL ----------
def mostrar_menu_con_promocion():
    """Muestra cada producto con su precio base y precio final."""
    print("=" * 65)
    print(" RESTAURANTE - MENU CON PROMOCION APLICADA")
    print(f" Categoria con descuento : {CATEGORIA_OBJETIVO}")
    print(f" Descuento               : {int(DESCUENTO*100)}%")
    print(f" Umbral de precio        : ${UMBRAL_PRECIO:,.0f}")
    print("=" * 65)
    print(f"{"Producto":<20} {"Categoria":<15} {"P.Base":>10} {"P.Final":>10} {"Estado":>10}")
    print("-" * 65)
 
    for producto in menu:
        nombre      = producto[0]
        categoria   = producto[1]
        precio_base = producto[2]
 
        # Llamada al modulo / funcion
        precio_final = calcular_precio_final(
            producto, CATEGORIA_OBJETIVO, UMBRAL_PRECIO)
 
        if precio_final < precio_base:
            estado = "!DESCUENTO!"
        else:
            estado = "Sin cambio"
 
        print(f"{nombre:<20} {categoria:<15} " +
              f"${precio_base:>8,.0f} ${precio_final:>8,.0f} {estado:>10}")
 
    print("=" * 65)
 
 
# Punto de entrada
if __name__ == "__main__":
    mostrar_menu_con_promocion()
  