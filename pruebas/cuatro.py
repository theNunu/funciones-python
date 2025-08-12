

paises_latam = ['Ecuador', 'Peru', 'Chile', 'Argentina', 'Bolivia', 'Panama', 'Paraguay', 'Mexico', 'Venzuela', 'Nicaragua']

print('pais del indice 0: ' + paises_latam[0])
print('pais del indice 2: ' + paises_latam[2])

print('imprimir paises en minuscula')
for p in paises_latam:
    print( p.lower())





print('imprimir la primera letra  EN MAYUSCULA  de cada pais')
for pais in paises_latam:
    print(pais[0].upper())



paises_con_vocal = []


for pais in paises_latam:
    if pais[0].lower() in 'aeiou':  # Verifica si la primera letra es vocal
        paises_con_vocal.append(pais.lower())

print("Países que comienzan con vocal:", paises_con_vocal)

print('imprimir paises  con menos de 6 caracteres')

paises_seis_o_menos = []
for pais in paises_latam:
    if len(pais) <= 6:
        print(pais)
        paises_seis_o_menos.append(pais)



paises = ', '.join(paises_seis_o_menos)
print('los paises son: ', paises)

