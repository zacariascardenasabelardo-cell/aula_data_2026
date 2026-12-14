"""Modelo del dominio académico."""
from datetime import datetime

class Estudiante:
    """Representa a un estudiante y su nota."""
    NOTA_MINIMA_APROBACION = 13.0

    def __init__(self, codigo, nombre, nota):
        self.codigo = codigo
        self.nombre = nombre
        self._nota = 0.0
        self.actualizar_nota(nota)
        self.fecha_registro = datetime.now()

    @property
    def nota(self):
        """Devuelve la nota actual."""
        return self._nota

    def actualizar_nota(self, nueva_nota):
        """Actualiza la nota después de validar el rango."""
        if isinstance(nueva_nota, bool) or not isinstance(nueva_nota, (int, float)):
            raise ValueError("La nota debe ser numérica.")
        if not 0 <= nueva_nota <= 20:
            raise ValueError("La nota debe estar entre 0 y 20.")
        self._nota = float(nueva_nota)

    def obtener_estado(self):
        """Retorna APROBADO o EN PROCESO."""
        return "APROBADO" if self.nota >= self.NOTA_MINIMA_APROBACION else "EN PROCESO"

    def __str__(self):
        return f"{self.codigo} | {self.nombre} | {self.nota:.2f} | {self.obtener_estado()}"
