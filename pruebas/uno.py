print(""" 
USO DEL IF NOT

se usa para comprobar si una condición es falsa.

""")

nombre = ""

if not nombre:
    #Las cadenas vacías ("") se consideran falsas en Python.
    print("El campo nombre está vacío.")


campeones = []
# campeones = ['alex', 'kevin', 'beracruz', 'maria del mar', 'brigite']
if not campeones:
    #Una lista vacía [] también se considera falsa.
    print('campeones esta vacio')
else:
    print('cameones tiene datos')
    print(', '.join(campeones))

edad = 15

if not edad >= 18:
    print("No eres mayor de edad.")