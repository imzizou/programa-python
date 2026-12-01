# Universidad Nacional Abierta y a Distancia - UNAD 
# Curso: Fundamentos de Programación (Código: 213022) 
# Fase 5 - Evaluación Final POA 
# Problema 5: Registro y clasificación de horas trabajadas por un equipo  

 
def procesar_jornada_laboral(matriz_recursos): 
    """ 
    Función que recibe la matriz de recursos, calcula la suma total de horas  
    semanales por persona y clasifica su jornada laboral según la lógica de negocio. 
    """ 
    resultados = [] 
     
    for fila in matriz_recursos: 
        nombre = fila[0] 
        # Sumar los valores numéricos correspondientes de Lunes a Viernes (índices 1 al 5) 
        total_horas = sum(fila[1:]) 
         
        # Aplicación de la lógica de negocio 
        if total_horas > 40: 
            clasificacion = "Sobretiempo" 
        else: 
            clasificacion = "Horario estándar" 
             
        # Guardar el resultado procesado en una tupla dentro de la lista 
        resultados.append((nombre, total_horas, clasificacion)) 
         
    return resultados 
 
def mostrar_informe(resultados): 
    """ 
    Función encargada de mostrar en pantalla un informe formateado y ordenado 
    con los nombres, el total de horas y la clasificación final de cada recurso. 
    """ 
    print("=" * 68) 
    print(f"{'INFORME DE CONTROL DE HORAS Y JORNADA LABORAL':^68}") 
    print("=" * 68) 
    print(f"{'Nombre del Recurso':<22} | {'Total Horas':<12} | {'Clasificación':<25}") 
    print("-" * 68) 
    
     
    for nombre, total, clasificacion in resultados: 
        print(f"{nombre:<22} | {total:<12.1f} | {clasificacion:<25}") 
         
    print("=" * 68) 
 
def main(): 
    """ 
    Función principal del programa que inicializa la matriz con los datos  
    del equipo y coordina la ejecución de los módulos de cálculo y salida. 
    """ 
    # Matriz con 4 recursos y las horas trabajadas de Lunes a Viernes 
    matriz_horas = [ 
        ["Carlos Pérez", 8.5, 9.0, 8.0, 9.5, 8.0], 
        ["Ana Gómez", 7.0, 6.5, 7.0, 7.5, 6.0], 
        ["Luis Torres", 9.0, 9.5, 9.0, 9.0, 9.5], 
        ["María Rodríguez", 8.0, 8.0, 8.0, 8.0, 8.0] 
    ] 
     
    # Invocación de la función de procesamiento 
    resultados_equipo = procesar_jornada_laboral(matriz_horas) 
     
    # Invocación de la función para mostrar el informe en consola 
    mostrar_informe(resultados_equipo) 
 
# Punto de ejecución principal del script 
if __name__ == "__main__": 
    main() 