#!/usr/bin/env python3
"""Módulo con una función que agrega texto al final de un archivo."""


def append_write(filename="", text=""):
    """Agrega text al final de un archivo UTF-8 y devuelve los caracteres."""
    with open(filename, "a", encoding="utf-8") as f:
        return f.write(text)
