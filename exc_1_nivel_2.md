# Ejercicio 1: Gestión de riesgo y priorización de pacientes

Trabajas como **analista de datos** en un centro médico especializado. Varios pacientes han enviado sus síntomas a través de un formulario online, pero los datos llegan en un formato desordenado y poco estructurado, y el equipo médico necesita que los organices para poder priorizar el orden de atención según la gravedad.

El departamento médico también te ha proporcionado un diccionario de niveles de riesgo por síntoma:

> **Nota:** los datos de entrada (lista de pacientes y diccionario de niveles de riesgo) forman parte del enunciado, pero no se incluyen en este documento.

## Objetivos

El objetivo es transformar estos datos en información útil para los médicos. A partir de los registros en bruto, debes:

- Convertir cada string en una estructura limpia (diccionario o similar).
- Separar y normalizar la lista de síntomas:
  - minúsculas
  - eliminar espacios
  - dividir correctamente por comas
- Asignar un riesgo a cada síntoma utilizando el diccionario de niveles de riesgo.
- Calcular el riesgo total de cada paciente sumando los valores.
- Ordenar los pacientes de mayor a menor riesgo para determinar la prioridad de atención.

## Importante

En este Nivel 2 ya no se te proporciona la lista de funciones que debes crear. Eres tú quien debe plantear qué funciones necesitas y cómo modularizar el proceso.

Aun así, se recomienda que:

- La función principal orqueste todos los pasos.
- Cada subfunción realice una sola tarea concreta (limpieza, conversión, cálculo, ordenación...).
- La lógica esté separada de forma limpia y coherente.
