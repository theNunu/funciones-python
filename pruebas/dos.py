paises = ['constantinopla', 'italia', 'grecia', 'egipto', 'polonia', 'alemania']

print(paises)
print(', '.join(paises))

paises.append('rusia')
print(paises)
print('Se usa la función len() para saber cuántos elementos tiene una lista.')
p = len(paises)
paises_longitud = []
print(p)
for pais in paises:
    len(pais)


print('longitud de cada elemento del array paises: ')
print(', '.join(paises_longitud))



print(' Verificar si un elemento existe: ')
if 'italia' in paises:  # ✅ así se hace en Python
    print('Italia existe')
else:
    print('ese elemento no existe')


for pais in paises:
    print(pais.upper())

