import numpy as np
import string
import random

MAYUSCULAS = string.ascii_uppercase
MINUSCULAS = string.ascii_lowercase
NUMEROS = string.digits
SIGNES = string.punctuation

def crear_contrasenya(chr_nb, majusculas=True, minusculas=True, numeros=True, signes=False) -> str:
    
    try:
        if chr_nb < 8:
            raise Exception("La clave tiene que ser como minimo de 8 caracteres")
        password = []
        cat_nb = majusculas + minusculas + numeros + signes
        values = np.random.multinomial(chr_nb - cat_nb, [1 / cat_nb] * cat_nb)
        values += 1
        idx = 0
        print
        if majusculas:
            chrs = [random.choice(MAYUSCULAS) for x in range(values[idx])]
            password.extend(chrs)
            idx += 1
        if minusculas:
            chrs = [random.choice(MINUSCULAS) for x in range(values[idx])]
            password.extend(chrs)
            idx += 1
        if numeros:
            chrs = [random.choice(NUMEROS) for x in range(values[idx])]
            password.extend(chrs)
            idx += 1
        if signes:
            chrs = [random.choice(SIGNES) for x in range(values[idx])]
            password.extend(chrs)
        rnd_password = np.array(password)
        np.random.shuffle(rnd_password)
        return "".join(rnd_password)
    except Exception as e:
        print(f"Error: {e}")
        
    


print(crear_contrasenya(7, signes=True))


