ejemplo_simple = (
    # Diccionario de asignaturas
    # Formato: codigo -> (
    #    nombre, semestre, creditos, {DNIs_matriculados}, {codigos_examenes}
    # )
    {
        "10001": (
            "Álgebra Lineal",
            1,
            6,
            {"11111111A", "22222222B"},
            {"EXA01"}
        ),
        "10002": (
            "Cálculo",
            1,
            6,
            {"11111111A", "33333333C"},
            {"EXC01", "EXC02"}
        ),
        "20001": (
            "Estructura de Datos",
            3,
            4.5,
            {"22222222B", "33333333C"},
            {"EXE01"}
        )
    },
    # Diccionario de estudiantes
    # Formato: DNI -> (
    #    nombre_completo, {codigos_asignaturas}, {codigos_examenes_realizados}
    # )
    {
        "11111111A": (
            "Juan Pérez",
            {"10001", "10002"},
            {"EXA01", "EXC01"}
        ),
        "22222222B": (
            "Ana López",
            {"10001", "20001"},
            {"EXA01", "EXE01"}
        ),
        "33333333C": (
            "Luis García",
            {"10002", "20001"},
            {"EXC02"}
        )
    },
    # Diccionario de exámenes
    # Formato: codigo_examen -> (
    #    descripcion, codigo_asignatura, fecha, {DNI: nota}
    # )
    {
        "EXA01": (
            "Parcial de Álgebra",
            "10001",
            "15/10/2025",
            {
                "11111111A": 7.5,
                "22222222B": 8.0
            }
        ),
        "EXC01": (
            "Parcial 1 de Cálculo",
            "10002",
            "20/10/2025",
            {
                "11111111A": 6.2
            }
        ),
        "EXC02": (
            "Parcial 2 de Cálculo",
            "10002",
            "10/12/2025",
            {
                "33333333C": 9.1
            }
        ),
        "EXE01": (
            "Examen final de Estructura de Datos",
            "20001",
            "18/12/2025",
            {
                "22222222B": 7.8
            }
        )
    }
)
