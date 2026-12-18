# Ejercicio 2: Clasificación de clientes de seguros

Trabajas como analista de datos en una compañía aseguradora. La empresa quiere calcular el riesgo de los clientes, el precio estimado de la póliza y la probabilidad de fraude, utilizando un código de comportamiento que ha sido generado por un modelo interno.

Tienes la siguiente lista de clientes:

```python
clients = [
    {"nom": "Ana", "edat": 42, "codi": 0},
    {"nom": "Carlos", "edat": 30, "codi": 2},
    {"nom": "Isabel", "edat": 55, "codi": 3},
    {"nom": "Jorge", "edat": 40, "codi": 1},
    {"nom": "Marta", "edat": 28, "codi": 0}
]
```

Y este diccionario con las categorías del sistema:

```python
nivells_seguro = {
    0: {"categoria": "Baix risc", "preu_base": 120, "fraude": 0.01},
    1: {"categoria": "Risc mitjà", "preu_base": 200, "fraude": 0.05},
    2: {"categoria": "Risc alt", "preu_base": 350, "fraude": 0.15},
    3: {"categoria": "Risc crític", "preu_base": 500, "fraude": 0.30}
}
```

El precio final se debe calcular con la fórmula:

```
preu_final = preu_base * (1 + edat/100)
```

## 🎯 Objetivos

- » Clasificar cada cliente utilizando `nivells_seguro` (sin `if`/`elif`).
- » Añadir:
  - la categoría
  - el precio base
  - la probabilidad de fraude
- » Calcular el precio final de la póliza con la fórmula dada.
- » Crear un DataFrame o diccionario con la información final.
- » Ordenar los clientes:
  - por probabilidad de fraude (descendente)
  - por precio final.

## ⚠️ Importante

Igual que en el Ejercicio 1, en este nivel eres tú quien debe definir las funciones necesarias. Se recomienda mantener el código modular, donde:

- » Cada función resuelve un paso del proceso.
- » La función principal delega todas las tareas.

## ✅ Resultado esperado

Un DataFrame o un diccionario con:

- Nom
- Edad
- Categoría
- Preu_base
- Preu_final
- Probabilitat_frau

Y un apartado de análisis donde se indique:

- Qué cliente tiene mayor probabilidad de fraude
- Cuál tiene el precio final más alto
- Quién sería prioritario de revisar manualmente
