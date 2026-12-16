# Ejercicio 2: Segmentación por riesgo de cesta de compra

Trabajas como analista de datos en el departamento de Marketing Digital. La empresa quiere mejorar la efectividad de las campañas de recuperación de cestas de compra abandonadas y necesita identificar qué clientes tienen más riesgo de abandono, qué segmento de comportamiento presentan y qué mensaje publicitario es el más adecuado para cada uno.

Dispones de un conjunto de datos con información básica de 10 clientes:

| Campo |
|-------|
| id_client |
| nom |
| edat |
| grup_edat |
| codi_comportament |

```python
clients = [
    {"id_client": 1, "nom": "Laura Serra", "edat": 23, "grup_edat": "18-25", "codi_comportament": 4},
    {"id_client": 2, "nom": "Marc Vidal", "edat": 35, "grup_edat": "26-40", "codi_comportament": 3},
    {"id_client": 3, "nom": "Ana López", "edat": 29, "grup_edat": "26-40", "codi_comportament": 2},
    {"id_client": 4, "nom": "Joan Riera", "edat": 19, "grup_edat": "18-25", "codi_comportament": 2},
    {"id_client": 5, "nom": "Mónica Pérez", "edat": 47, "grup_edat": "41-60", "codi_comportament": 4},
    {"id_client": 6, "nom": "Luis García", "edat": 52, "grup_edat": "41-60", "codi_comportament": 1},
    {"id_client": 7, "nom": "Pilar Sánchez", "edat": 61, "grup_edat": "60+", "codi_comportament": 3},
    {"id_client": 8, "nom": "Eva Martín", "edat": 38, "grup_edat": "26-40", "codi_comportament": 0},
    {"id_client": 9, "nom": "Diego Romero", "edat": 24, "grup_edat": "18-25", "codi_comportament": 1},
    {"id_client": 10, "nom": "Núria Costa", "edat": 33, "grup_edat": "26-40", "codi_comportament": 4}
]
```

El departamento de CRM ha definido manualmente:

## Códigos de comportamiento

- `0` → Navega pero no añade productos
- `1` → Añade productos pero no llega al checkout
- `2` → Llega al checkout pero no paga
- `3` → Cesta de compra abandonada hace menos de 24 h
- `4` → Cesta de compra abandonada hace más de 24 h

## Factores según código de comportamiento

| Código | Factor |
|--------|--------|
| 0 | 0.10 |
| 1 | 0.25 |
| 2 | 0.50 |
| 3 | 0.75 |
| 4 | 0.90 |

## Factores según grupo de edad

| Grupo de edad | Factor |
|---------------|--------|
| 18–25 | 1.20 |
| 26–40 | 1.00 |
| 41–60 | 0.85 |
| 60+ | 0.70 |

## Fórmula del riesgo final

```
riesgo_final = factor_codigo * factor_edad
```

Una vez procesados los clientes, debes ser capaz de responder:

1. ¿Qué clientes se deben contactar primero en una campaña de retargeting?
2. ¿Qué diferencias hay entre clientes con el mismo comportamiento pero de edades diferentes? (Por ejemplo: ¿un cliente joven que abandona la cesta de compra hace 24 h tiene el mismo riesgo que uno de más edad?)
3. ¿Qué clientes presentan tan poco interés que no vale la pena invertir presupuesto en ellos?
4. ¿Qué cliente sería el más rentable de recuperar?

Interpretando el riesgo final y el segmento.

## ⚙️ Requisitos técnicos de tu programa

Deberás construir un sistema modular utilizando varias funciones y, sobre todo, **sin utilizar `if`/`elif`/`else` para hacer la segmentación**.

> **Importante**

Para resolver este ejercicio, deberás:

- Desarrollar un sistema modular con las siguientes funciones:
- Se debe implementar con un **diccionario de diccionarios**, sin condiciones.

```
procesar_clients  # se debe alimentar de las funciones siguientes:
obtener_segment_i_factor
obtenir_factor_edat
calcular_risc
mostrar_dataframe o mostrar_diccionari
mostrar_respostes
main_marketing  # orquesta todas las funciones
```

- Escribir primero el algoritmo paso a paso, indicando claramente qué operaciones hará cada función.
- Escribir el código de cada función.
