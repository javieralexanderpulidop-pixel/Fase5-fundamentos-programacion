
# Programa: Promociones de un restaurante

# Matriz de productos
menu = [
    ["Hamburguesa especial", "Platos principales", 25000],
    ["Pizza familiar", "Platos principales", 35000],
    ["Limonada natural", "Bebidas", 8000],
    ["Ensalada Cesar", "Entradas", 18000],
    ["Filete de pollo", "Platos principales", 28000],
    ["Gaseosa", "Bebidas", 5000],
    ["Sopa de verduras", "Entradas", 12000],
    ["Carne a la plancha", "Platos principales", 32000]
]

# Condiciones de la promocion
categoria_objetivo = "Platos principales"
umbral = 20000
descuento = 0.15


# Funcion para calcular el precio final
def calcular_precio_final(categoria, precio_base):

    if categoria == categoria_objetivo and precio_base > umbral:
        precio_final = precio_base - (precio_base * descuento)
    else:
        precio_final = precio_base

    return precio_final


# Mostrar los productos y sus precios
print("==============================================")
print("          PROMOCIONES DEL RESTAURANTE")
print("==============================================")

print(f"{'PRODUCTO':<25} {'PRECIO BASE':>15} {'PRECIO FINAL':>15}")
print("-" * 58)

for producto in menu:

    nombre = producto[0]
    categoria = producto[1]
    precio_base = producto[2]

    precio_final = calcular_precio_final(categoria, precio_base)

    print(f"{nombre:<25} ${precio_base:>14,.0f} ${precio_final:>14,.0f}")

print("-" * 58)

input("\nPresione ENTER para finalizar el programa...")



