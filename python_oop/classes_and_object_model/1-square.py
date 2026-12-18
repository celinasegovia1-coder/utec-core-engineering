#!/usr/bin/env python3
"""Módulo que define una clase Square con tamaño privado."""


class Square:
    """Representa un cuadrado."""

    def __init__(self, size):
        """Inicializa el cuadrado con su tamaño."""
        self.__size = size
