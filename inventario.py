# inventario.py

inventario = {}

def mostrar_inventario():
    print("\n📦 Inventario actual:")
    if not inventario:
        print("No hay productos registrados.")
    else:
        for producto, cantidad in inventario.items():
            print(f"- {producto}: {cantidad}")

def agregar_producto(nombre, cantidad):
    inventario[nombre] = inventario.get(nombre, 0) + cantidad
    print(f"Producto '{nombre}' agregado con cantidad {cantidad} ✅")

def actualizar_producto(nombre, cantidad):
    if nombre in inventario:
        inventario[nombre] = cantidad
        print(f"Producto '{nombre}' actualizado a {cantidad} unidades 🔄")
    else:
        print("El producto no existe ❌")

def eliminar_producto(nombre):
    if nombre in inventario:
        inventario.pop(nombre)
        print(f"Producto '{nombre}' eliminado 🗑️")
    else:
        print("El producto no existe ❌")

def menu():
    while True:
        print("\n--- MENÚ ---")
        print("1. Mostrar inventario")
        print("2. Agregar producto")
        print("3. Actualizar producto")
        print("4. Eliminar producto")
        print("5. Salir")

        opcion = input("Elige una opción: ")

        if opcion == "1":
            mostrar_inventario()
        elif opcion == "2":
            nombre = input("Nombre del producto: ")
            cantidad = int(input("Cantidad: "))
            agregar_producto(nombre, cantidad)
        elif opcion == "3":
            nombre = input("Producto a actualizar: ")
            cantidad = int(input("Nueva cantidad: "))
            actualizar_producto(nombre, cantidad)
        elif opcion == "4":
            nombre = input("Producto a eliminar: ")
            eliminar_producto(nombre)
        elif opcion == "5":
            print("¡Hasta luego! 👋")
            break
        else:
            print("Opción inválida ❌")

if __name__ == "__main__":
    menu()
