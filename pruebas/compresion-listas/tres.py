print(""" 
🎯 Ejemplos avanzados aplicados a listas de países

""")
print('  1. Países que empiezan con vocal (una sola línea)')

paises = ['Argentina', 'Brasil', 'Ecuador', 'Italia', 'Uruguay', 'Perú']

paises_vocal = [p.lower() for p in paises if p[0].lower() in 'aeiou']
print(paises_vocal)