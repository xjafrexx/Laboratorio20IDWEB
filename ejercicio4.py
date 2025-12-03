ingreso_mensual = float(input("Ingrese ingreso mensual: "))
ingreso_anual = ingreso_mensual * 12 + ingreso_mensual * 2

impuesto_tramo1 = 0
impuesto_tramo2 = 0
impuesto_tramo3 = 0
impuesto_tramo4 = 0

if ingreso_anual <= 20000:
    impuesto_tramo1 = 0
else:
    impuesto_tramo1 = 0

if ingreso_anual > 20000:
    if ingreso_anual <= 50000:
        impuesto_tramo2 = (ingreso_anual - 20000) * 0.10
    else:
        impuesto_tramo2 = 30000 * 0.10

if ingreso_anual > 50000:
    if ingreso_anual <= 100000:
        impuesto_tramo3 = (ingreso_anual - 50000) * 0.20
    else:
        impuesto_tramo3 = 50000 * 0.20

if ingreso_anual > 100000:
    impuesto_tramo4 = (ingreso_anual - 100000) * 0.30

total_impuesto = impuesto_tramo1 + impuesto_tramo2 + impuesto_tramo3 + impuesto_tramo4
tasa_efectiva = (total_impuesto / ingreso_anual) * 100

print("Ingreso anual:", ingreso_anual)
print("Impuesto tramo [0-20000]:", impuesto_tramo1)
print("Impuesto tramo <20000-50000]:", impuesto_tramo2)
print("Impuesto tramo <50000-100000]:", impuesto_tramo3)
print("Impuesto tramo >100000:", impuesto_tramo4)
print("Total impuestos:", total_impuesto)
print("Tasa efectiva:", tasa_efectiva, "%")