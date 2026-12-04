# #condicionales
# num = int(input("Ingresa un numero: "))
# # if- else
# if num > 20:
#    print("El numero que elegiste es: {num}. y es mayor a 20")
# else:
#    print("El numero que elegiste es:{num}. y es un numero menor a 20")
# '''
# La variable num es menor a 20, por lo que el bloque de código de else será ejecutado.
# Es decir que vamos a imprimir "Número menor a 20"
# '''
num = float(input('Ingrese su nota para calificarla:'))
if num <= 7 and num >= 6:
   print("Su nota a sido: {num}. Su calificacion es: Sobresaliente.")
elif num < 6 and num >= 4:
   print("Su nota a sido: {num}. Su calificacion es: Aprobado")
elif num < 4 and num >= 1:
   print("Su nota a sido: {num}. Su calificacon es: Reprobado")
else: 
   print(f'Su nota a sido: {num}. Porfavor ingresar un dato valido para el sistema')
# '''
# A pesar de que num es mayor que 50 y 100, la primera condicional que se cumpla es la única que se ejecutará.
# Es por eso que solo imprimirá: "Número mayor a 50"
# '''
# if num < 60:
#    print("Número menor a 50")

# #No se cumple con la condicional, por lo que no se ejecuta el bloque de código