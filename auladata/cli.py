"""Interfaz de consola."""
from auladata.reports import generar_reporte
from auladata.services import RegistroAcademico

def mostrar_menu():
    print("\nAULADATA – GESTOR ACADÉMICO")
    print("1. Registrar  2. Buscar  3. Listar  4. Reporte  0. Salir")

def registrar(registro):
    estudiante = registro.registrar_estudiante(
        input("Código: "), input("Nombre: "), input("Nota (0–20): ")
    )
    print("Registro exitoso:", estudiante)

def buscar(registro):
    print(registro.buscar_estudiante(input("Código: ")))

def listar(registro):
    estudiantes = registro.listar_estudiantes()
    if not estudiantes:
        print("Todavía no hay estudiantes.")
        return
    for estudiante in estudiantes:
        print(estudiante)

def ejecutar_menu():
    registro = RegistroAcademico()
    acciones = {
        "1": registrar, "2": buscar, "3": listar,
        "4": lambda sistema: print(generar_reporte(sistema))
    }
    while True:
        mostrar_menu()
        opcion = input("Selecciona una opción: ").strip()
        if opcion == "0":
            print("Gracias por utilizar AULADATA.")
            break
        accion = acciones.get(opcion)
        if accion is None:
            print("Opción no válida.")
            continue
        try:
            accion(registro)
        except (ValueError, LookupError) as error:
            print("No se pudo completar:", error)
