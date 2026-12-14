"""Servicios y reglas de negocio."""
from auladata.models import Estudiante
from auladata.validators import validar_codigo, validar_nombre, validar_nota

class RegistroAcademico:
    """Administra estudiantes y operaciones académicas."""
    def __init__(self):
        self._estudiantes = {}

    def registrar_estudiante(self, codigo, nombre, nota):
        codigo = validar_codigo(codigo)
        nombre = validar_nombre(nombre)
        nota = validar_nota(nota)
        if codigo in self._estudiantes:
            raise ValueError(f"El código {codigo} ya está registrado.")
        estudiante = Estudiante(codigo, nombre, nota)
        self._estudiantes[codigo] = estudiante
        return estudiante

    def buscar_estudiante(self, codigo):
        codigo = validar_codigo(codigo)
        estudiante = self._estudiantes.get(codigo)
        if estudiante is None:
            raise LookupError(f"No existe el estudiante {codigo}.")
        return estudiante

    def listar_estudiantes(self):
        return sorted(self._estudiantes.values(), key=lambda item: item.codigo)

    def calcular_promedio(self):
        if not self._estudiantes:
            return 0.0
        return sum(e.nota for e in self._estudiantes.values()) / len(self._estudiantes)

    def contar_por_estado(self):
        conteo = {"APROBADO": 0, "EN PROCESO": 0}
        for estudiante in self._estudiantes.values():
            conteo[estudiante.obtener_estado()] += 1
        return conteo

    def cantidad_estudiantes(self):
        return len(self._estudiantes)
