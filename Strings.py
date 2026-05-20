#Arreglo paralelos 
texto = "Guia semanal numero 8."
print(f"Texto original: {texto}")

subcadena = texto[5:12]
print(f"Texto subcadena: {subcadena}")

psicion = texto.find("numero")
print(f"La palabra numero comienza en el indice: {psicion}")

modificar = texto.replace("8","9")
print(f"Texto modificado: {modificar} ")

partes = texto.split(" ")
print(f"Texto dividido en partes: {partes} ")
#Codigo agregado por jhonatan (Main)
nombres = ["Cristian","Dayron", "Mauricio" ]
edades =[25, 20, 30]
#Creamos una funcion para buscar la edad de un nombre
def buscar_edad_paralela(nombre_buscar):
    if nombre_buscar in nombres:
        indice = nombres.index(nombre_buscar)
        return edades[indice]
    return None
#Buscamos edad del arreglo de nombres
for i in  range(len(nombres)):
    print(f"{nombres[i]} tiene {edades[i]} años.")

#Uso de diccionarios
print("----Uso de diccionarios----")
usuarios= [
    {"Nombre": "Cristian","Email": "cristian@gmail.com", "Ciudad": "Arequipa"},
    {"Nombre": "Dayron", "Email": "dayron@gmail.com", "Ciudad": "Lima"},
    {"Nombre": "Mauricio", "Email": "mauricio@gmail.com", "Ciudad": "Cajamarca"},
    {"Nombre": "Maria", "Email": "maria@gmail.com", "Ciudad": "Cajamarca"},
    {"Nombre": "Mathias", "Email": "mathias@gmail.com", "Ciudad": "Cajamarca"}
]
print ("----Buscar por ciudad ----")
for usuario in usuarios:
    if usuario["Ciudad"] == "Cajamarca":
        print(f"{usuario['Nombre']} vive en Cajamarca.")
print("----Diccionario completo----")
for usuario in usuarios:
    print(f"Nombre: {usuario['Nombre']}, Email: {usuario['Email']}, Ciudad: {usuario['Ciudad']}")
print("----Ordenar por nombre----")
personas_ordenadas = sorted(usuarios, key=lambda x: x["Nombre"])
print("Nombres ordenados:")
for p in personas_ordenadas:
        print(f"  • {p['Nombre']}")