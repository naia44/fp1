# Ejercicio 1:

#PARTE 1 -----------
    # Escriba una función llamada scale_tuple que tome como 
    # parámetros una tupla de números y un número.

    # Debe devolver una nueva tupla cuyos elementos sean el 
    # resultado de multiplicar cada valor de la tupla original 
    # por el número dado.

# Datos ______
tupla = (1, 2, 3)
num = 10

# Código ______
def scale_tuple(tupla, num):

    mult = []
    for i in tupla:
        result = i * num
        mult.append(result)
    return tuple(mult)

