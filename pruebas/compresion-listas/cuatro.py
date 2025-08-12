word = 'hola'
word = len(word)
print(word)

paises = ['constantinopla', 'italia', 'grecia', 'egipto', 'polonia', 'alemania']

print(paises)
print(', '.join(paises))


print('Se usa la función len() para saber cuántos elementos tiene una lista.')
p = len(paises)
paises_longitud = []
print(p)
print('longitud de cada elemento: ')
for pais in paises:
    pais = len(pais)
    pais = str(pais)
    paises_longitud.append(pais)


print('longitud de cada elemento del array paises: ')
print(', '.join(paises_longitud))
