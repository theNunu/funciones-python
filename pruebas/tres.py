paises_hispanos = ['brazil', 'ecuador', 'colombia', 'peru', 'venezuela', 'Afgansitan']


#if not 
#se usa para comprobar si una condición es falsa.
pais_hispano = 'mexico'
if not pais_hispano in paises_hispanos:
    print(f'no existe {pais_hispano}')

else:
    print(f'SI exsite {pais_hispano}')



NUM = 10
print(len(paises_hispanos))
if len(paises_hispanos) < NUM:
    print('no tiene ni 10 paises')
    
cantidad_paises =len(paises_hispanos)
print(f'el array tiene una cantidad de {cantidad_paises} paises')
paises_hispanos.append('Siria')
cantidad_paises =len(paises_hispanos)
print(f'el array tiene una cantidad de {cantidad_paises} paises')

country = ''
for country in paises_hispanos:
    print(country.upper())

print('ordenar los pasises alfabeticamente')

paises_hispanos.sort()

for c in paises_hispanos:
    print(c)



