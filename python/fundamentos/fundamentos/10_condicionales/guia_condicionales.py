# 2. Verificador de Edad y Acceso
# Pide al usuario su año de nacimiento. Calcula su edad y muestra si es mayor de edad (18+). Si tiene menos de 18, indica cuántos años le faltan para la mayoría de edad.
año_actual = 2026
año_nacimiento = int(input("Ingresa tu año de nacimiento: "))

edad = año_actual - año_nacimiento

if edad >= 18:
    print(f"Tienes {edad} años. Eres mayor de edad, acceso permitido.")
else:
    faltan = 18 - edad
    print(f"Tienes {edad} años. Eres menor de edad, te faltan {faltan} años para cumplir los 18.")

# 3. Calculadora de Descuentos
# Solicita el precio de un producto y la cantidad comprada. Si el total supera los $100, aplica un 15% de descuento. Muestra el subtotal, el descuento aplicado y el total final.
precio = float(input("Ingresa el precio del producto: "))
cantidad = int(input("Ingresa la cantidad comprada: "))

subtotal = precio * cantidad

if subtotal > 100:
    descuento = subtotal * 0.15
else:
    descuento = 0

total = subtotal - descuento

print("Subtotal:", subtotal)
print("Descuento:", descuento)
print("Total final:", total)

# 12. Buscador de Elementos
# Crea una lista de 10 ciudades. Pide al usuario que ingrese el nombre de una ciudad y el programa debe decir si la ciudad se encuentra en la lista y en qué índice (posición) está.

ciudades = ["Santiago", "Madrid", "Lima", "Bogotá", "Buenos Aires", "Quito", "Montevideo", "Caracas", "México", "San José"]

buscar = input("Ingresa el nombre de una ciudad: ")

if buscar in ciudades:
    for i in range(10):
        if ciudades[i] == buscar:
            print("La ciudad está en la lista, en el índice:", i)
else:
    print("La ciudad no se encuentra en la lista.")