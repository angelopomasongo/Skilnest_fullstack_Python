# #ejercicio 1
# # 1. ¿Qué imprime el saludo?
# # *
# # Mensaje inicial
# nombre = "Alex"
# print("Hola", nombre)

# # 6. ¿Qué valores imprime el siguiente ejemplo introductorio?
# # *
# for n in range(1, 4):
#     print(n)

# # 8. ¿Qué imprime la conversión de tipos?
# # *
# print(int(7.9), float(3), type("5"))


# texto = "PYTHON web"
# print(texto.lower().replace("web", "3").upper())

# # 11. ¿Qué imprime este código?
# # *
# palabra = "banana"
# print(palabra.count("a"), palabra.find("na"), palabra[0])


# print("A12".isalnum(), "ABC".isalpha(), "123".isdigit(), "ABC".islower(), "ABC".isupper())

datos = [4, 8, 12]
datos[1] = 10
datos.append(20)
datos.pop(0)
print(datos)

a = [1, 2] * 2 + [3]
print(a[1:4])

p = {"nombre": "Sol", "edad": 16}
print("edad" in p, p.get("curso", "Sin curso"), len(p))

a = {"x": 1}
b = a.copy()
b.update({"x": 2})
a.clear()
print(len(a), b["x"])

a = float(input("Primera nota: "))
b = float(input("Segunda nota: "))
promedio = (a + b) / 2
if promedio >= 6:
    print("Sobresaliente")
elif promedio >= 4:
    print(f"Aprobado: {promedio}")
else:
    print("Reprobado")

nombres = ["Ana", "Luis", "Eva"]
nombres.reverse()
if nombres.index("Ana") == 2:
    print(nombres[0])
else:
    print("Ana")


t = (9, 3, 6)
a = [9, 3, 6]
b = sorted(a)
a.sort(reverse=True)
if sum(t) == 18 and max(t) - min(t) == 6:
    print(b[0], a[0], t[:2])
else:
    print("Error")

codigo = "AB12"
if len(codigo) == 4 and codigo.isalnum() and not codigo.isalpha():
    print("Válido")
elif codigo.isdigit() or codigo.islower():
    print("Revisar")
else:
    print("Inválido")

usuarios = {"u1": {"edad": 18, "cursos": ["Python", "Web"]}}
u = usuarios["u1"]
if u["edad"] >= 18 and "Python" in u["cursos"]:
    print(u["cursos"][1])
else:
    print("Sin acceso")

stock = {"a": 2, "b": 4, "c": 1}

x = stock.pop("b")
del stock["c"]
if "b" not in stock and x == 4:
    print(len(stock))
else:
    print(0)


n = 25
if n > 10:
    print("A")
if n > 20:
    print("B")
elif n > 5:
    print("C")
else:
    print("D")

edad = 18
if edad >= 18:
    print("Mayor de edad")
else:
    print("Menor de edad")

a = float(input("Nota 1: "))
b = float(input("Nota 2: "))



# Soliciten el nombre y tres notas decimales. Guarden las notas en una lista. 
# Si alguna está fuera de 1.0 a 7.0 inclusive, informen que los datos no son válidos y
#  no calculen resultados. Si son válidas, calculen el promedio, la nota mayor y la menor.
#  Clasifiquen el promedio sin redondearlo previamente: sobresaliente desde 6.0; aprobado desde 4.0 
# hasta menos de 6.0; reprobado por debajo de 4.0. Muestren nombre, promedio con dos decimales, mayor,
#  menor y clasificación con f-strings.

nombre = input("Ingrese su nombre: ")

calificacion1 = float(input("Ingrese su calificacion 1: "))
calificacion2 = float(input("Ingrese su calificacion 2: "))
calificacion3 = float(input("Ingrese su calificacion 3: "))

lista = [calificacion1, calificacion2, calificacion3]


if (calificacion1 < 1.0 or calificacion1 > 7.0 or
    calificacion2 < 1.0 or calificacion2 > 7.0 or
    calificacion3 < 1.0 or calificacion3 > 7.0):
    print("Los datos no son válidos")
else:

    promedio = sum(lista) / len(lista)
    mayor = max(lista)
    menor = min(lista)


    if promedio >= 6.0:
        clasificacion = "Sobresaliente"
    elif promedio >= 4.0:
        clasificacion = "Aprobado"
    else:
        clasificacion = "Reprobado"
    print(f"Nombre: {nombre}")
    print(f"Promedio: {promedio:.2f}")
    print(f"Nota mayor: {mayor}")
    print(f"Nota menor: {menor}")
    print(f"Clasificación: {clasificacion}")

#  Desafío 2 — Sistema de compra y descuentos
# *
# Creen el catálogo {"cuaderno": 2000, "lapiz": 1000, "mochila": 15000} en pesos chilenos. 
# Soliciten nombre del cliente, producto y cantidad. Usen lower() para normalizar el producto y 
# al menos otro método de strings para el nombre o la cantidad. Verifiquen que el producto exista y
#  que la cantidad sea un entero positivo. Supongan que se ingresan cantidades en formato entero 
# (pueden ser negativas). Si los datos son válidos calculen subtotal y descuento: desde $30.000, 15%; 
# desde $15.000 y menos de $30.000, 10%; por debajo de $15.000, 0%. Muestren cliente, producto, cantidad, subtotal, descuento en pesos y total. Si hay un error, informen el motivo y no calculen la venta.

# Ejemplo: Sol, MOCHILA, 2 → subtotal $30.000; descuento $4.500; total $25.500.
# Prueben mochila x1, cuaderno x2 y un producto inexistente.

catalogo = {"cuaderno": 2000, "lapiz": 1000, "mochila": 15000}

cliente = input("Nombre del cliente: ").title()
producto = input("Producto: ").lower()
cantidad = int(input("Cantidad: "))

if producto not in catalogo:
    print("Error: el producto no existe")
elif cantidad <= 0:
    print("Error: la cantidad debe ser mayor a 0")
else:
    subtotal = catalogo[producto] * cantidad

    if subtotal >= 30000:
        descuento = subtotal * 0.15
    elif subtotal >= 15000:
        descuento = subtotal * 0.10
    else:
        descuento = 0

    total = subtotal - descuento

    print(f"Cliente: {cliente}")
    print(f"Producto: {producto}")
    print(f"Cantidad: {cantidad}")
    print(f"Subtotal: ${subtotal}")
    print(f"Descuento: ${descuento:.0f}")
    print(f"Total: ${total:.0f}")


# Desafío 3 — Acceso a evento tecnológico
# *
# Soliciten nombre ficticio, edad entera, categoría, inscripción (si/no, sin tilde)
#  y código. Normalicen categoría e inscripción con lower(). Almacenen los datos en un diccionario 
# y definan una tupla con las categorías permitidas: estudiante y expositor. Supongan que el código
#  contiene únicamente caracteres ASCII. El código debe tener exactamente seis caracteres alfanuméricos,
#  e iniciar con dos letras "LV" mayúsculas (pueden usar slicing). El acceso requiere edad entre 15 y 99
#  inclusive, categoría permitida, inscripción "si" y código válido. Si hay varios problemas, informen
#  el primero según este orden: edad, categoría, inscripción ("no" o valor distinto de "si"), código. Si 
# todo se cumple muestren acceso autorizado y el nombre. Utilicen if/elif/else y operadores lógicos.

# Supongan que la edad ingresada es un entero.
# Ejemplo: Sol, 15, ESTUDIANTE, SI, LV1234 → Acceso autorizado: Sol.
# Prueben una edad de 14, categoría visitante y código LV12-4.


categorias_permitidas = ("estudiante", "expositor")

nombre = input("Nombre: ")
edad = int(input("Edad: "))
categoria = input("Categoría: ").lower()
inscripcion = input("Inscripción (si/no): ").lower()
codigo = input("Código: ")

datos = {
    "nombre": nombre,
    "edad": edad,
    "categoria": categoria,
    "inscripcion": inscripcion,
    "codigo": codigo
}

if datos["edad"] < 15 or datos["edad"] > 99:
    print("Acceso denegado: edad fuera del rango permitido (15 a 99).")
elif datos["categoria"] not in categorias_permitidas:
    print("Acceso denegado: categoría no permitida.")
elif datos["inscripcion"] != "si":
    print("Acceso denegado: inscripción no válida.")
elif len(datos["codigo"]) != 6 or not datos["codigo"].isalnum() or datos["codigo"][:2] != "LV":
    print("Acceso denegado: código inválido.")
else:
    print(f"Acceso autorizado: {datos['nombre']}")