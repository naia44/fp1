from ejemplo_simple import ejemplo_simple

# EJERCICIO 1: Listar estudiantes de una asignatura ------------------
def estudiantes_matriculados(ejemplo_simple, codigo_asignatura):
    asignaturas = ejemplo_simple[0]
    estudiantes = ejemplo_simple[1]

    # Primero obtenemos los dni matriculados en esa asignatura
    dnis_matriculados = asignaturas[codigo_asignatura][3]

    #Ahora buscamos los nombres correspondientes a los dni
    nombres = []
    for dni in dnis_matriculados:
        nombre = estudiantes[dni][0]
        nombres.append(nombre)
    
    # Los ordenamos 
    nombres.sort()
    return nombres
# -----------------------------------------------------------------

# EJERCICIO 2: Calcular la nota media de un estudiante ------------
def avarage_mark(ejemplo_simple, dni_estudiante):
    estudiantes = ejemplo_simple[1]
    examenes = ejemplo_simple[2]

    examenes_realizados = estudiantes[dni_estudiante][2]

    lista_examenes = []
    for examen in examenes_realizados:
        nota = examenes[examen][3][dni_estudiante]
        lista_examenes.append(nota)

    nota_media = float(sum(lista_examenes) / len(lista_examenes))

    return nota_media
# -----------------------------------------------------------------

# EJERCICIO 3: Encontrar asignaturas sin exámenes -----------------
# Devolver un diccionario donde las claves sean los códigos de las 
# asignaturas que no tienen ningún examen asociado, y los valores 
# sean los nombres de esas asignaturas.

def no_test_subjects(ejemplo_simple):
    asignaturas = ejemplo_simple[0]
    sin_examen = {}

    for asignatura in asignaturas:
        if asignaturas[asignatura][4] == {}:
            sin_examen[asignatura] = asignaturas[asignatura][0]
    return sin_examen
# -----------------------------------------------------------------

# EJERCICIO 4: Obtener el ránking de estudiantes por nota media ---
# Generar una lista de tuplas (DNI, nombre_completo, nota_media) 
# con todos los estudiantes que hayan realizado al menos un examen, 
# ordenada de mayor a menor por la nota media.

def students_ranking(ejemplo_simple):
    estudiantes = ejemplo_simple[1]

    lista_ranking = []
    for dni in estudiantes:
        nombre = estudiantes[dni][0]
        nota_media = avarage_mark(ejemplo_simple, dni)
        tupla = (dni, nombre, nota_media)
        lista_ranking.append(tupla)
    return lista_ranking


# Aquí para imprimir el resultado en pantalla
print(students_ranking(ejemplo_simple))