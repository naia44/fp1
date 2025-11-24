from ejemplo_simple import ejemplo_simple


# -----------------------------------------------------------------------
# EJERCICIO 13: Dar de baja a un estudiante de una asignatura -----------
# Dado un DNI de un estudiante y un código de una asignatura, eliminar la 
# matrícula del estudiante en esa asignatura. La función debe actualizar 
# tanto el diccionario de estudiantes como el de asignaturas, y además 
# eliminar todas las notas del estudiante en los exámenes de esa asignatura.

def baja_estudiante(ejemplo_simple, dni_estudiante, codigo_asignatura):
    asignaturas = ejemplo_simple[0]
    estudiantes = ejemplo_simple[1]
    examenes = ejemplo_simple[2]

    asignaturas[codigo_asignatura][3].remove(dni_estudiante)

    estudiantes[dni_estudiante][1].remove(codigo_asignatura)

    for i in examenes:
        if examenes[i][1] == codigo_asignatura:
            dic_notas = examenes[i][3]
            del dic_notas[dni_estudiante]
    
    return ejemplo_simple

# Aquí para imprimir el resultado en pantalla ----------------------------
print(baja_estudiante(ejemplo_simple, "22222222B", "10001"))