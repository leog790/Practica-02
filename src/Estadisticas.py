def analizar_texto(texto):
    lineas = texto.split(".")
    total_lineas = len(lineas)
    total_palabras = 0
    for linea in lineas:
       palabras = linea.split()
       total_palabras+= len(palabras)

    promedio = total_palabras / total_lineas
        
    print("total de lineas: ",total_lineas)
    print("total de palabras: ",total_palabras)
    print("Promedio: ",round(promedio,2))

    print("Lineas por encima del promedio (", round(promedio,2),"palabras): ")
    for linea in lineas:
       palabras = linea.split()
       if len(palabras) > promedio:
           print(linea + " (",len(palabras),"palabras)" )