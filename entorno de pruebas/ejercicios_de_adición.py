from ejemplo_simple import ejemplo_simple


# EJERCICIO 5: Matricular un estudiante en una asignatura ---------
# Dado un DNI de un estudiante existente y un código de una 
# asignatura existente, matricular al estudiante en esa asignatura. 
# La función debe actualizar tanto el diccionario de estudiantes como 
# el de asignaturas, y verificar que el estudiante no esté ya matriculado.

def matricular_estudiante(ejemplo_simple, dni_estudiante, codigo_asignatura):
    asignaturas = ejemplo_simple[0]
    estudiantes = ejemplo_simple[1]

    if dni_estudiante not in codigo_asignatura:
        dnis = asignaturas[codigo_asignatura][3]
        dnis.add(dni_estudiante)
        conjunto_asignaturas = estudiantes[dni_estudiante][1]
        conjunto_asignaturas.add(codigo_asignatura)

    return ejemplo_simple
# -----------------------------------------------------------------

# EJERCICIO 6: Crear un nuevo examen ------------------------------
# Dados los datos de un nuevo examen (código, descripción, código 
# de asignatura, fecha), añadirlo a la estructura. El examen debe 
# crearse sin notas inicialmente. La función debe actualizar el 
# diccionario de exámenes y el conjunto de exámenes de la asignatura 
# correspondiente.

def new_exam(ejemplo_simple, codigo_examen, descripcion, codigo_asignatura, fecha):
    asignaturas = ejemplo_simple[0]
    examenes = ejemplo_simple[2]

    conjunto_examenes = asignaturas[codigo_asignatura][4]
    conjunto_examenes.add(codigo_examen)

    examenes[codigo_examen] = (descripcion, codigo_asignatura, fecha, {})

    return ejemplo_simple
# -----------------------------------------------------------------

# EJERCICIO 7: Registrar la nota de un estudiante en un examen ----
# Dado un código de un examen, un DNI de un estudiante y una nota, 
# registrar esa calificación. La función debe verificar que el 
# estudiante esté matriculado en la asignatura del examen y actualizar 
# tanto el diccionario de exámenes como el conjunto de exámenes realizados 
# por el estudiante.

def mark_register(ejemplo_simple, codigo_examen, dni_estudiante, nota):
    asignaturas = ejemplo_simple[0]
    estudiantes = ejemplo_simple[1]
    examenes = ejemplo_simple[2]

    codigo_asignatura = examenes[codigo_examen][1]
    if dni_estudiante in asignaturas[codigo_asignatura][3]:
        dic_examenes = examenes[codigo_examen][3]
        dic_examenes[dni_estudiante] = nota
        examenes_realizados = estudiantes[dni_estudiante][2]
        examenes_realizados.add(codigo_examen)

    return ejemplo_simple
# -----------------------------------------------------------------

# EJERCICIO 8: Matricular listado estudiantes en una asignatura ----
# Dada una lista de estudiantes, representados mediante tuplas (DNI, 
# nombre y apellido), y el código de una asignatura, comprobar si el 
# estudiante y el código de asignatura ya existen para actuar en 
# consecuencia. Crear los nuevos estudiantes si no existen y matricular 
# a todos los estudiante en esa asignatura sólo si existe.

def matricular_estudiantes(ejemplo_simple, lista_estudiantes, codigo_asignatura):
    asignaturas = ejemplo_simple[0]
    estudiantes = ejemplo_simple[1]

    if codigo_asignatura in asignaturas.keys():
        for estudiante in lista_estudiantes:
            if estudiante[0] not in estudiantes.keys():
                dni = estudiante[0]
                nombre = estudiante[1]
                estudiantes[dni] = (nombre, {codigo_asignatura})
                asignaturas[codigo_asignatura][3].add(dni)
    return ejemplo_simple
# -----------------------------------------------------------------


# Aquí para imprimir el resultado en pantalla ----------------------------------------
print(matricular_estudiantes(ejemplo_simple, [("44444444D", "Pepito Grillo")], "10002"))