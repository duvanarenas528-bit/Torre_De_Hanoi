
import requests



url = "https://restcountries.com/v3.1/region/europe"


response = requests.get(url)


if response.status_code != 200:
    print("Esta mal al consumir la API")  
    exit()  


data = response.json()



paises = []
for country in data:

    nombre = country["name"]["common"]

    mapa = country["maps"]["googleMaps"]

    paises.append({"nombre": nombre.lower(), "mapa": mapa})


paises.sort(key=lambda x: x["nombre"])



def busqueda_lineal(lista, objetivo):
    """
    Algoritmo de búsqueda lineal (O(n)).
    Recorre uno a uno todos los países hasta encontrar el buscado.
    """
    objetivo = objetivo.lower()  
    for pais in lista:
        if pais["nombre"] == objetivo:  
            return pais  
    return None  



def busquedaBinaria(lista, objetivo):
    """
    Algoritmo de búsqueda binaria (O(log n)).
    Requiere que la lista esté ordenada previamente.
    Divide la lista en mitades hasta encontrar el país.
    """
    inicio, fin = 0, len(lista) - 1  
    objetivo = objetivo.lower()  

    while inicio <= fin:  
        medio = (inicio + fin) // 2  

        if lista[medio]["nombre"] == objetivo:
            return lista[medio]  
        elif lista[medio]["nombre"] < objetivo:
            inicio = medio + 1  
        else:
            fin = medio - 1 

    return None  



print("___ Búsqueda de países en Europeos __")
print("1) Búsqueda lineal")
print("2) Búsqueda binaria")


opcion = input("Seleccione el tipo de búsqueda: ")


pais_buscar = input("Inserte el nombre del país: ")



if opcion == "1":
    resultado = busqueda_lineal(paises, pais_buscar)  
elif opcion == "2":
    resultado = busquedaBinaria(paises, pais_buscar)  
else:
    print("Opción no válida") 
    resultado = None



if resultado:  
    print(f"País encontrado:")
    print(f"Nombre: {resultado['nombre'].capitalize()}") 
    print(f"URL: {resultado['mapa']}")  
else:
    print("País no encontrado")  