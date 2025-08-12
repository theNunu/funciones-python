#juego_ahorcado/palabras.py
parole = [
    "anything",
    "cow",
    "bathroom",
    "dress",
    "gospel",
    "bicycle",
    "girafe"

]

def parole_mayuscula(parole = parole):
    parole_upper = [p.upper() for p in parole]
    print(', '.join(parole_upper))
    return parole_upper


import random
def bring_random_parolo(parole = parole):
    parole_random = random.choice(parole)
    print(f'la palabra es: {parole_random}')
    return parole_random


def codificar_random_parole():
    random_word = bring_random_parolo(parole)
    # print(f'la palabra codificada es: {random_word}')

    for p in random_word:
        print(f'letra: {p.upper()}')

    print(f"""   

        {p} {p} {p}
    """)
    return random_word




