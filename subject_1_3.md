# Ejercicio 1: Generador de contraseñas seguras

Eres analista de datos dentro del departamento de Ciberseguridad de una empresa tecnológica. Se ha detectado que la mayoría de los trabajadores siguen utilizando contraseñas muy débiles como "Asdf1234", fechas de cumpleaños o combinaciones fáciles de adivinar. Por este motivo, el responsable del departamento te ha pedido desarrollar un generador de contraseñas seguras, totalmente parametrizable y modular.

## 📝 Requisitos del generador

Debes crear una función principal y todas las subfunciones necesarias para:

- » Generar contraseñas de longitud variable.
- » Decidir si deben incluir:
  - Mayúsculas
  - Minúsculas
  - Números
  - Signos especiales
- » Asegurarte de que como mínimo aparece un carácter de cada tipo seleccionado.
- » Aleatorizar completamente la contraseña.
- » Retornar la contraseña generada.

## 📍 Nota importante

Explora el funcionamiento del módulo `random` de la librería `numpy`.

La función principal del generador debe tener valores por defecto, exactamente los siguientes:

```python
majuscules=True
minuscules=True
numeros=True
signes=False
```

Estos parámetros son obligatorios y forman parte del diseño del sistema.

## 👁️ Ejemplo de uso esperado

Imagen ejemplo `crear_contrasenya`. Salida posible.
