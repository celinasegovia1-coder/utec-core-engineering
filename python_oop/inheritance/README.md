# Python - Herencia y polimorfismo

Ejercicios sobre herencia entre clases, reutilización de comportamiento y polimorfismo en Python.

## Archivos

- `base_geometry.py`: clase base BaseGeometry con area() sin implementar y un validador de enteros.
- `1-rectangle.py`: clase Rectangle que hereda de BaseGeometry y valida width y height con integer_validator.
- `2-rectangle.py`: clase Rectangle con area() implementado y __str__ con el formato [Rectangle] ancho/alto.
- `1-square.py`: clase Square que hereda de Rectangle, con size validado y area() implementado.
- `2-square.py`: clase Square con __str__ propio que muestra [Square] ancho/alto.