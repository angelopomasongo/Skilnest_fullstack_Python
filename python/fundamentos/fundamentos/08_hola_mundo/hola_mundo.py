# hola_mundo.py (Versión SIN respuestas)


# 1. Imprime "Hola, mundo"
#    Reemplaza el comentario con el código necesario para que, al ejecutar,
#    aparezca en pantalla la frase "Hola, mundo".
#    Ejemplo de uso: print("Mensaje")
# ---------------------------------------------------------------
print('Hola, mundo')




# 2. Imprime "Hola, Valeria" con el nombre en una variable
#    a) Concatenación usando comas
#    b) Concatenación usando +
# ---------------------------------------------------------------
nombre = "Valeria"
saludo = "Hola,"


# a) Usando comas
print(saludo, nombre)


# b) Usando +
print(saludo + " " + nombre)




# 3. Imprime "Hola 156!" con el número en una variable
#    a) Usando comas
#    b) Usando + (esto podría dar error si no conviertes el número a str)
# ---------------------------------------------------------------
numero = 156


# a) Usando comas
print('Hola', numero, "!")


# b) Usando +
# print('hola' + " " + numero + "!")
print('hola' + " " + str(numero) + "!")



# 4. Imprime "Me encanta comer X e Y" con dos de tus comidas favoritas
#    a) Usando .format()
#    b) Usando f-strings
# ---------------------------------------------------------------
comida1 = "pizza"
comida2 = "hamburguesas"


# a) Con .format()
print('Me encanta comer {} y {}'.format(comida1, comida2))


# b) Con f-string
print(f'Me encanta comer {comida1} y {comida2}')




# Desafío bonus: Usa al menos un método de cadena adicional.
# Ejemplo: .upper(), .lower(), .replace(), etc.
# ---------------------------------------------------------------
print(f'Me encanta comer {comida2.upper()} con {nombre.lower()}')

#crear una lista con las letras separadas de la palabra 
#"parangaricutirimicuaro"
#crear 4 variables con las palabras utulizando las letras 
#de esta lista (utilizando posiciones)
#uniendo en una frase final
letra = ["p", "a", "r", "a", "n", "g", "a", "r","i","c","u","t","i","r","i","m","i","c","u","a","r","o"]
#rio
palabra1 = letra[2].upper() + letra[8] + letra[21]
print(palabra1)

#cortar
palabra2 = letra[9].upper() + letra[21] + letra[2] + letra[11] + letra[1] + letra[7]
print(palabra2)

#paga
palabra3 = letra[0] + letra[1] + letra[5] + letra[3]
print(palabra3)

#aura
palabra4 = letra[1].upper() + letra[10] + letra[2] + letra[3]
print(palabra4)