# Ejercicio 1: Selección de Personal

Trabajas como analista de datos en el departamento de RRHH de una empresa. Se ha abierto una nueva oferta laboral interna y la empresa ha decidido que solo las primeras 10 personas que se inscriban podrán participar en el proceso de selección.

Por ello, te han encargado desarrollar una herramienta sencilla en Python que actúe como formulario de inscripción y sistema de clasificación inicial. Este formulario debe permitir introducir, para cada candidato/a:

- **Nombre y Apellidos**
- **Teléfono de contacto**
- **Años de experiencia dentro de la empresa**
- **Conocimiento de Catalán (0–3 puntos)**
  - 0 = sin conocimiento
  - 1 = hasta nivel B1
  - 2 = nivel B2
  - 3 = C1 o superior
- **Dominio de Excel (0–3 puntos)**
  - 0 = nivel básico
  - 1 = uso de funciones
  - 2 = tablas dinámicas
  - 3 = Visual Basic y Macros
- **Título académico (0–3 puntos)**
  - 0 = ESO
  - 1 = FP
  - 2 = Universidad
  - 3 = Máster o superior

Asegurándose de que toda la información introducida es correcta y entra dentro de los valores permitidos. A partir de estos datos, el programa deberá calcular una puntuación total aplicando el peso de la experiencia (años * 1.5) y sumándole los puntos de catalán, excel y titulación, y a continuación clasificar automáticamente a cada persona según los umbrales establecidos por la empresa:

- **Prioridad Alta** → puntuación ≥ 12
- **Candidato adecuado** → 8 ≤ puntuación < 12
- **No prioritario** → puntuación < 8

Cada vez que alguien complete el formulario, se debe mostrar su puntuación individual. Cuando ya se hayan inscrito exactamente diez personas, la herramienta debe dejar de aceptar nuevos registros y generar un informe final en pantalla, ordenado primero según la prioridad y, en caso de empate, por la puntuación obtenida. Este informe debe incluir el nombre, el teléfono y la puntuación de cada candidato para que el departamento de RRHH pueda contactarlos rápidamente.
