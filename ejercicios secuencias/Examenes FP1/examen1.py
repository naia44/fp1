# Datos
weekly_readings = [
    [   # Week 1
        (75, 120), (80, 115), (78, 118), (77, 126),
        (76, 117), (79, 110), (74, 112)
    ],

    [   # Week 2
        (76, 120), (75, 115), (78, 129), (77, 124),
        (80, 113), (79, 132), (78, 110)
    ]
]

# Escriba aquí su código
def systolic_pressure_risk(weekly_readings):

    result = []
    for i in range(len(weekly_readings)):
        superior = 0
        inferior = 0
        for j in range(len(weekly_readings[i])):
            if weekly_readings[i][j][1] > 119:
                superior += 1
            elif weekly_readings[i][j][1] <= 119:
                inferior += 1
        if superior > inferior:
            result.append(True)
        else:
            result.append(False)
    return result

print(systolic_pressure_risk(weekly_readings))