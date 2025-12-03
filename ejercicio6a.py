def normalizar(lista, modo):
    if modo not in ["minmax", "zscore", "unit"]:
        return None
    
    nueva_lista = []
    
    if modo == "minmax":
        minimo = lista[0]
        maximo = lista[0]
        for num in lista:
            if num < minimo:
                minimo = num
            if num > maximo:
                maximo = num
        
        rango = maximo - minimo
        if rango == 0:
            return None
        
        for num in lista:
            nuevo_valor = (num - minimo) / rango
            nueva_lista.append(nuevo_valor)
    
    elif modo == "zscore":
        suma = 0
        for num in lista:
            suma = suma + num
        media = suma / len(lista)
        
        suma_cuadrados = 0
        for num in lista:
            suma_cuadrados = suma_cuadrados + (num - media) ** 2
        varianza = suma_cuadrados / len(lista)
        desviacion = varianza ** 0.5
        
        if desviacion == 0:
            return None
        
        for num in lista:
            nuevo_valor = (num - media) / desviacion
            nueva_lista.append(nuevo_valor)
    
    elif modo == "unit":
        suma_cuadrados = 0
        for num in lista:
            suma_cuadrados = suma_cuadrados + num ** 2
        norma = suma_cuadrados ** 0.5
        
        if norma == 0:
            return None
        
        for num in lista:
            nuevo_valor = num / norma
            nueva_lista.append(nuevo_valor)
    
    return nueva_lista

n = int(input("Cuantos numeros desea ingresar: "))
valores = []
for i in range(n):
    num = float(input("Ingrese numero: "))
    valores.append(num)

print("minmax:", normalizar(valores, "minmax"))
print("zscore:", normalizar(valores, "zscore"))
print("unit:", normalizar(valores, "unit"))
print("Original:", valores)