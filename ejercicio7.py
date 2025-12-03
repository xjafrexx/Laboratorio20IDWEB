estudiantes = []

while True:
    print("\nMENU")
    print("1. Agregar estudiante")
    print("2. Mostrar estudiantes")
    print("3. Mostrar estudiante con mejor promedio")
    print("4. Buscar por nombre")
    print("5. Eliminar por nombre")
    print("6. Salir")
    
    opcion = input("Seleccione una opción: ")
    
    if opcion == "1":
        nombre = input("Ingrese nombre: ")
        edad = int(input("Ingrese edad: "))
        promedio = float(input("Ingrese promedio: "))
        
        estudiante = {
            "nombre": nombre,
            "edad": edad,
            "promedio": promedio
        }
        estudiantes.append(estudiante)
        print("Estudiante agregado")
    
    elif opcion == "2":
        if len(estudiantes) == 0:
            print("No hay estudiantes registrados")
        else:
            for est in estudiantes:
                print("Nombre:", est["nombre"], "- Edad:", est["edad"], "- Promedio:", est["promedio"])
    
    elif opcion == "3":
        if len(estudiantes) == 0:
            print("No hay estudiantes registrados")
        else:
            mejor = estudiantes[0]
            for est in estudiantes:
                if est["promedio"] > mejor["promedio"]:
                    mejor = est
            print("Mejor estudiante:")
            print("Nombre:", mejor["nombre"], "- Edad:", mejor["edad"], "- Promedio:", mejor["promedio"])
    
    elif opcion == "4":
        nombre_buscar = input("Ingrese nombre a buscar: ")
        encontrado = False
        for est in estudiantes:
            if est["nombre"] == nombre_buscar:
                print("Nombre:", est["nombre"], "- Edad:", est["edad"], "- Promedio:", est["promedio"])
                encontrado = True
                break
        if not encontrado:
            print("Estudiante no encontrado")
    
    elif opcion == "5":
        nombre_eliminar = input("Ingrese nombre a eliminar: ")
        encontrado = False
        for i in range(len(estudiantes)):
            if estudiantes[i]["nombre"] == nombre_eliminar:
                estudiantes.pop(i)
                print("Estudiante eliminado")
                encontrado = True
                break
        if not encontrado:
            print("Estudiante no encontrado")
    
    elif opcion == "6":
        print("Saliendo...")
        break
    
    else:
        print("Opción inválida")