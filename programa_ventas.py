import csv, sys
from pathlib import Path

def leer_ventas(file):
    try:
        #acá abro el archivo, después lo cargo con DictReader y lo devuelvo como una lista de diccionarios
        with open(Path(file).resolve(), mode='r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            return list(reader)

    except Exception:
        return "Error. Check if file exists."

def ingresos_por_genero(sales):
    try:
        #itera sobre los géneros existentes y después lo pasa a set y de vuelta a lista para que no se repitan
        genres = [f.get("genero") for f in sales]
        genres = list(set(genres))
        genredict = {}
        #hace la suma por género iterando sobre ellos y la lista de diccionarios con los precios
        for i in genres:
            genredict[i] = sum(float(j['precio']) for j in sales if j['genero'] == i)
        return genredict
    except:
        return "Error"

def generar_informe(file):
    try:
        #ejecuta las funciones anteriores y guarda sus outputs
        alldatasales = leer_ventas(file)
        salespergenre = ingresos_por_genero(alldatasales)
        total = 0  #esta variable es la que termina con el ingreso total luego de sumarse las ventas por género


        print("Ingresos por género:")
        print()
        #itera sobre las tuplas clave valor que crea el .items() y los imprime + suma el valor a total 
        for i in salespergenre.items():
            print(f"{i[0].title()} : ${i[1]}")
            total += i[1]

        print()
        print(f"Ingreso total: ${total}")
    except:
        pass
 

if len(sys.argv) > 1:
    try:
        generar_informe(str(sys.argv[1]))
    except Exception:
        print("Error")


