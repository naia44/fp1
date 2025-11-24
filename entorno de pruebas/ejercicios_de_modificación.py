from ejemplo_simple import ejemplo_simple


# EJERCICIO 9: Actualizar nota estudiante en un examen -----------------
# Dado un código de examen, un DNI de un estudiante y una nueva nota, 
# modificar la calificación existente. La función debe verificar que el 
# estudiante haya realizado ese examen previamente.

def mark_update(ejemplo_simple, codigo_examen, dni_estudiante, nueva_nota):
    estudiantes = ejemplo_simple[1]
    examenes = ejemplo_simple[2]

    if dni_estudiante in examenes[codigo_examen][3]:
        examenes[codigo_examen][3][dni_estudiante] = nueva_nota
    return ejemplo_simple
# -----------------------------------------------------------------------

# EJERCICIO 10: Cambiar el semestre de una asignatura -------------------
# Dado un código de una asignatura y un nuevo número de semestre (entre 1 y 8), 
# actualizar el semestre de impartición de esa asignatura.

def cambiar_semestre(ejemplo_simple, codigo_asignatura, nuevo_semestre):
    asignaturas = ejemplo_simple[0]

    lista_asignatura = list(asignaturas[codigo_asignatura])
    lista_asignatura[1] = nuevo_semestre
    
    asignaturas[codigo_asignatura] = lista_asignatura
    return ejemplo_simple
# -----------------------------------------------------------------------

# EJERCICIO 11: Renombrar una asignatura --------------------------------
# Dado un código de una asignatura y un nuevo nombre, actualizar el nombre 
# de la asignatura en el diccionario correspondiente.

def renombrar_asignatura(ejemplo_simple, codigo_asignatura, nombre_asignatura):
    asignaturas = ejemplo_simple[0]

    lista_asignatura = list(asignaturas[codigo_asignatura])
    lista_asignatura[0] = nombre_asignatura
    asignaturas[codigo_asignatura] = tuple(lista_asignatura)
    return ejemplo_simple
# -----------------------------------------------------------------------

# EJERCICIO 12: Cambiar todos los nombres de examenes ----------------
# Cambiar todos los códigos de los examenes añadiendo un guion después 
# del prefijo "EX", dando como resultado nuevos códigos del tipo EX-P01. 
# Modificar todos los códigos de examen existentes en la estructura.

def cambiar_nombres(ejemplo_simple):
    asignaturas = ejemplo_simple[0]
    estudiantes = ejemplo_simple[1]
    examenes = ejemplo_simple[2]

# Actualizamos los nombres de los exámenes
    nuevos_examenes = {}
    for examen, datos in examenes.items():
        nuevo_codigo = examen.replace("EX", "EX-")
        nuevos_examenes[nuevo_codigo] = datos

    examenes.clear()
    examenes.update(nuevos_examenes)

# Actualizamos el nombre de los exámenes en las asignaturas

    for asignatura in asignaturas:
        conjunto_examenes = asignaturas[asignatura][4]
        nuevo_conjunto = set()
        for codigo in conjunto_examenes:
            nuevo_codigo = codigo.replace("EX", "EX-", 1)
            nuevo_conjunto.add(nuevo_codigo)
        
        conjunto_examenes.clear()
        conjunto_examenes.update(nuevo_conjunto)

# Actualizamos el nombre de los exámenes en los estudiantes matriculados
    for estudiante in estudiantes:
        conjunto_examenes = estudiantes[estudiante][2]
        nuevo_conjunto = set()
        for examen in conjunto_examenes:
            nuevo_codigo = examen.replace("EX", "EX-")
            nuevo_conjunto.add(nuevo_codigo)
        
        conjunto_examenes.clear()
        conjunto_examenes.update(nuevo_conjunto)

# Devolvemos toda la función
    return ejemplo_simple
# -----------------------------------------------------------------------

# Aquí para imprimir el resultado en pantalla ----------------------------
print(cambiar_nombres(ejemplo_simple))