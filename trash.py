nombres = ["Juan", "María", "Pedro"]

import random


def obtener_nombre_aleatorio(nombres = nombres):
    
    for n in nombres:
        print(n)
    print("\nnombre aleatorio: ")
    print(random.choice(nombres))
    nombre_obtenido = random.choice(nombres)  
    return  nombre_obtenido


obtener_nombre_aleatorio( )

def mostrar_cada_letra():
    found_name = obtener_nombre_aleatorio(nombres)
    print(f"nombre obentido: {found_name}")
    for l in found_name:
        print(f"letra {l}")
    return found_name

mostrar_cada_letra()
