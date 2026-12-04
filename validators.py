"""Validaciones reutilizables."""
def validar_codigo(codigo):
    if not isinstance(codigo, str) or not codigo.strip():
        raise ValueError("El código no puede estar vacío.")
    return codigo.strip().upper()

def validar_nombre(nombre):
    if not isinstance(nombre, str) or not nombre.strip():
        raise ValueError("El nombre no puede estar vacío.")
    return " ".join(nombre.split())

def validar_nota(nota):
    if isinstance(nota, bool):
        raise ValueError("La nota debe ser numérica.")
    try:
        valor = float(nota)
    except (TypeError, ValueError):
        raise ValueError("La nota debe ser un número.") from None
    if not 0 <= valor <= 20:
        raise ValueError("La nota debe estar entre 0 y 20.")
    return valor