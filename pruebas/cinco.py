print("""
TERCERA PARTE: Reto 7 (crear lista con la cantidad de letras)
""")
paises_latam = ['Ecuador', 'Peru', 'Chile', 'Argentina', 'Bolivia', 'Panama', 'Paraguay', 'Mexico', 'Venzuela', 'Nicaragua']

longitudes = []

for pais in paises_latam:
    longitudes.append(len(pais))
       # print(', '.join(campeones))

print("Longitudes de los países:", longitudes)

print('🔴 RETO 8: Crear un nuevo array con los países que tienen más de 6 letras')

paises_mas_largos = []

for pais in paises_latam:
    if len(pais) > 6:
        paises_mas_largos.append(pais)

     


paises = ', '.join(paises_mas_largos)
# print("Países con más de 6 letras:", paises_mas_largos)
print("Países con más de 6 letras:", paises)