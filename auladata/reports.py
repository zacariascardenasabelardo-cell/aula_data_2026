"""Generación de reportes."""
def generar_reporte(registro):
    estudiantes = registro.listar_estudiantes()
    conteo = registro.contar_por_estado()
    lineas = [
        "REPORTE ACADÉMICO – AULADATA", "=" * 42,
        f"Estudiantes: {registro.cantidad_estudiantes()}",
        f"Promedio: {registro.calcular_promedio():.2f}",
        f"Aprobados: {conteo['APROBADO']}",
        f"En proceso: {conteo['EN PROCESO']}", "-" * 42, "DETALLE"
    ]
    lineas.extend(str(e) for e in estudiantes) if estudiantes else lineas.append("No hay registros.")
    return "\n".join(lineas)