print("""

 ¿Se pueden usar dos bucles en una comprensión?
¡Sí! Puedes tener dos for en una sola línea. Eso se llama COMPRESION ANIDADA
""")
print('🟡 EJEMPLO CON DOS for: combinar listas')
frutas = ['manzana', 'pera']
colores = ['roja', 'verde']

combinaciones = [f + ' ' + c for f in frutas for c in colores]
print(combinaciones)


# print('se comporta como: ')


# for f in frutas:
#     for c in colores:
#         combinaciones.append(f + ' ' + c)
