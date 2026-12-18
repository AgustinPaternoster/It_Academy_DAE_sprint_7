import numpy as np
import string
import random

MAYUSCULAS = string.ascii_uppercase
MINUSCULAS = string.ascii_lowercase
NUMEROS = string.digits
SIGNES = string.punctuation



def crear_contrasenya(chr_nb, majusculas=True, minusculas=True, numeros=True, signes=False) -> str:
    password = []
    cat_nb = majusculas + minusculas + numeros + signes
    idx = np.random.multinomial(chr_nb - cat_nb, [1 / cat_nb] * cat_nb)
    idx += 1
    print
    if majusculas:
        chrs = [random.choice(MAYUSCULAS) for x in range(idx[0])]
        password.extend(chrs)
    if minusculas:
        chrs = [random.choice(MINUSCULAS) for x in range(idx[1])]
        password.extend(chrs)
    if numeros:
        chrs = [random.choice(NUMEROS) for x in range(idx[2])]
        password.extend(chrs)
    if signes:
        chrs = [random.choice(SIGNES) for x in range(idx[3])]
        password.extend(chrs)
    rnd_password = np.array(password)
    np.random.shuffle(rnd_password)
    return "".join(rnd_password)


print(crear_contrasenya(12, signes=True))


