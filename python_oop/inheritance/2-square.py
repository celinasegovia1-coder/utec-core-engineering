#!/usr/bin/env python3
"""Módulo que define una clase Square con su propia descripción."""
Rectangle = __import__('2-rectangle').Rectangle


class Square(Rectangle):
    """Representa un cuadrado."""

    def __init__(self, size):
        """Inicializa el cuadrado validando su tamaño."""
        self.integer_validator("size", size)
        self.__size = size
        super().__init__(size, size)

    def area(self):
        """Devuelve el área del cuadrado."""
        return self.__size * self.__size

    def __str__(self):
        """Devuelve la descripción del cuadrado."""
        return "[Square] {}/{}".format(self.__size, self.__size)
