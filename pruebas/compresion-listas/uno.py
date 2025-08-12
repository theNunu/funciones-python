print(""" 
    list comprehension  | Compresion de listas
    Estructura básica:
    nueva_lista = [expresión for elemento in iterable]

    Es lo mismo que:

    nueva_lista = []
    for elemento in iterable:
    nueva_lista.append(expresión)

""")

print('✅ EJEMPLOS BÁSICOS')
print('Multiplicar cada número por 2')
numeros = [1, 2, 3, 4, 5]
dobles = [x * 2 for x in numeros]
print(dobles)  # [2, 4, 6, 8, 10]

print('Multiplicar cada número por 3 SIN USAR COMPRESIONDE LISTAS')
numbers = [3, 6, 9, 12, 15]
numbers_x_3 = []

for num in numbers:
    numbers_x_3.append(num * 3)

print(numbers_x_3)

print('convertir palabras en mayucula')

words = ['sick', 'heal', 'work out', 'watch out', 'gospel']

words_in_Mayuscula = [w.upper()for w in words]
print(words_in_Mayuscula)
print('obtner la longitud de cada palabra de words')
words_len= [len(w)for w in words]
print(words_len)