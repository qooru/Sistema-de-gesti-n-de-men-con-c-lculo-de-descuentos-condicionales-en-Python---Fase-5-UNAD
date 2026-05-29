# 1. Matriz con los productos (Mínimo 6 productos)
menu = [
    ["Hamburguesa Gourmet", "Plato Fuerte", 15000],
    ["Papas Supremas", "Entrada", 8000],
    ["Limonada Cerezada", "Bebida", 5500],
    ["Pizza Personal", "Plato Fuerte", 18000],
    ["Torta de Chocolate", "Postre", 7000],
    ["Filete de Pollo", "Plato Fuerte", 14000]
]

# 2. Función para calcular el precio final (Módulo obligatorio)
def calcular_precio_final(producto, categoria_objetivo, precio_minimo):
    categoria = producto[1]
    precio_base = producto[2]
    
    # Aplicamos el 15% de descuento solo si cumple ambas condiciones
    if categoria == categoria_objetivo and precio_base > precio_minimo:
        return precio_base * 0.85
    else:
        return precio_base

# Variables de control
carrito = []
total = 0

# 3. Lógica principal de compra
continuar = "si"
while continuar == "si":
    print("\n--- MENU DEL RESTAURANTE ---")
    print("Producto             | Categoria    | Precio")
    print("---------------------------------------------")
    for p in menu:
        print(f"{p[0]:<20} | {p[1]:<12} | ${p[2]}")
    
    # Anuncio de la promoción (Más claro para el cliente)
    print("\n************************************************")
    print("  ¡GRAN PROMO! 15% de descuento en platos que: ")
    print("  1. Sean 'Plato Fuerte'")
    print("  2. Cuesten más de $14,000")
    print("************************************************")
    
    pedido = input("\n¿Qué producto deseas agregar?: ")
    
    encontrado = False
    for p in menu:
        if pedido.lower() in p[0].lower():
            p_base = p[2]
            # Usamos la función para procesar el precio
            p_final = calcular_precio_final(p, "Plato Fuerte", 14000)
            
            # Guardamos los datos para el resumen final
            carrito.append([p[0], p_base, p_final])
            total += p_final
            
            print(f"✅ ¡Este producto fue agregado a tu carro!")
            encontrado = True
            break
            
    if not encontrado:
        print("❌ Lo sentimos, ese producto no existe en el menú.")
        
    continuar = input("\n¿Deseas pedir algo más? (si/no): ").lower()

# 4. Salida: Resumen final de compra (Factura detallada)
print("\n---------------------------------------------")
print("             RESUMEN DE TU COMPRA")
print("---------------------------------------------")
print("Producto             | P. Base    | P. Final")
print("---------------------------------------------")

for item in carrito:
    nombre = item[0]
    base = item[1]
    final = item[2]
    
    print(f"{nombre:<20} | ${base:<10} | ${final}")
    
    # Mensaje adicional si el precio final es menor al base
    if final < base:
        print(f"   > ¡Ahorraste por la promoción!")

print("---------------------------------------------")
print(f"VALOR TOTAL A PAGAR: ${total}")
print("---------------------------------------------")
print("        ¡Gracias por tu compra! 🎉")
