import numpy as np

def normalizar(lista, modo):
    if modo not in ["minmax", "zscore", "unit"]:
        return None
    
    array = np.array(lista)
    
    if modo == "minmax":
        minimo = np.min(array)
        maximo = np.max(array)
        rango = maximo - minimo
        
        if rango == 0:
            return None
        
        resultado = (array - minimo) / rango
        return resultado.tolist()
    
    elif modo == "zscore":
        media = np.mean(array)
        desviacion = np.std(array)
        
        if desviacion == 0:
            return None
        
        resultado = (array - media) / desviacion
        return resultado.tolist()
    
    elif modo == "unit":
        norma = np.linalg.norm(array)
        
        if norma == 0:
            return None
        
        resultado = array / norma
        return resultado.tolist()

n = int(input("Cuantos numeros desea ingresar: "))
valores = []
for i in range(n):
    num = float(input("Ingrese numero: "))
    valores.append(num)

print("minmax:", normalizar(valores, "minmax"))
print("zscore:", normalizar(valores, "zscore"))
print("unit:", normalizar(valores, "unit"))
print("Original:", valores)