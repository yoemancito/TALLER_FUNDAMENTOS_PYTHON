#1.	Dada una cantidad en pesos, obtener la equivalencia en dólares, asumiendo que la unidad cambiaria es un dato desconocido.

"""def pesos_a_dolares(pesos, tipo_cambio):
    dolares = pesos / tipo_cambio
    return dolares

pesos = float(input("Ingrese la cantidad en pesos: "))
tipo_cambio = float(input("Ingrese el tipo de cambio (pesos por dólar): "))

resultado = pesos_a_dolares(pesos, tipo_cambio)

print("El equivalente en dólares es:", resultado)"""

#2.	Hacer un programa de descubra cual es el numero mayor y menor, en un numero de 4 cifras.

"""def encontrar_mayor_menor(numero):
    digitos = [int(d) for d in str(numero)]
    return max(digitos), min(digitos)

numero = int(input("Ingrese un número de 4 cifras: "))
if 1000 <= numero <= 9999:
    mayor, menor = encontrar_mayor_menor(numero)
    print("El número mayor es:", mayor)
    print("El número menor es:", menor)
else:    print("Por favor, ingrese un número de 4 cifras válido.")"""

#3.	Hallar la masa si sabemos que la presión, el volumen y la temperatura de una masa de aire se relacionan por la formula:
#Masa=(presión*volumen) / (0.37*(temperatura+460))

"""def calcular_masa(presion, volumen, temperatura):
    masa = (presion * volumen) / (0.37 * (temperatura + 460))
    return masa
presion = float(input("Ingrese la presión (en psi): "))
volumen = float(input("Ingrese el volumen (en pies cúbicos): "))
temperatura = float(input("Ingrese la temperatura (en grados Fahrenheit): "))
masa = calcular_masa(presion, volumen, temperatura)
print("La masa del aire es:", masa, "libras")"""

#4.	Calcular el numero de pulsaciones que una persona debe tener por cada 10 segundos de ejercicio, si la formula es:
#Num.pulsaciones=(220-edad)/10

"""def calcular_pulsaciones(edad):
    pulsaciones = (220 - edad) / 10
    return pulsaciones  
edad = int(input("Ingrese su edad: "))
pulsaciones = calcular_pulsaciones(edad)
print("El número de pulsaciones por cada 10 segundos de ejercicio es:", pulsaciones)"""

#5.	En un hospital existen 3 áreas: Ginecología, Pediatría, Traumatología. El presupuesto anual del hospital se reparte conforme a la siguiente tabla:
#Área 			Porcentaje del Presupuesto
#Ginecología 			40%
#Traumatología		30%
#Pediatría			30%
#Obtener la cantidad de dinero que recibirá cada área, para cualquier monto presupuestal.

"""def calcular_presupuesto(presupuesto):
    ginecologia = presupuesto * 0.40
    traumatologia = presupuesto * 0.30
    pediatria = presupuesto * 0.30
    return ginecologia, traumatologia, pediatria
presupuesto = float(input("Ingrese el monto presupuestal anual del hospital: "))
ginecologia, traumatologia, pediatria = calcular_presupuesto(presupuesto)
print("El área de Ginecología recibirá:", ginecologia)
print("El área de Traumatología recibirá:", traumatologia)
print("El área de Pediatría recibirá:", pediatria)"""


#6. Tres personas deciden invertir su dinero para fundar una empresa. Cada una de ellas invierte una cantidad distinta. Obtener el porcentaje que cada uno invierte con respecto a la cantidad total invertida

"""def calcular_porcentajes(inversion1, inversion2, inversion3):
    total_invertido = inversion1 + inversion2 + inversion3
    porcentaje1 = (inversion1 / total_invertido) * 100
    porcentaje2 = (inversion2 / total_invertido) * 100
    porcentaje3 = (inversion3 / total_invertido) * 100
    return porcentaje1, porcentaje2, porcentaje3
inversion1 = float(input("Ingrese la cantidad invertida por la primera persona: "))
inversion2 = float(input("Ingrese la cantidad invertida por la segunda persona: "))
inversion3 = float(input("Ingrese la cantidad invertida por la tercera persona: "))
porcentaje1, porcentaje2, porcentaje3 = calcular_porcentajes(inversion1, inversion2, inversion3)
print("El porcentaje invertido por la primera persona es:", porcentaje1, "%")
print("El porcentaje invertido por la segunda persona es:", porcentaje2, "%")
print("El porcentaje invertido por la tercera persona es:", porcentaje3, "%")"""


#7.	Un alumno desea saber cuál será su promedio general en las tres materias que cursa y cuál será el promedio que obtendrá en cada una de ellas. Estas materias se evalúan como se muestra a continuación: 
#La calificación de matemáticas se obtiene de la siguiente manera:
#Examen 90%
#Promedio de tareas 10%
#En esta materia se pidió un total de tres tareas.

#La calificación de física se obtiene de la siguiente manera:
#Examen 80%
#Promedio de tareas 20%
#En esta materia se pidió un total de dos tareas.

#La calificación de Química se obtiene de la siguiente manera:
#Examen 85%
#Promedio de tareas 15%
#En esta materia se pidió un total de tres tareas.

"""def calcular_promedio(matematicas, tareas_matematicas, fisica, tareas_fisica, quimica, tareas_quimica):
    promedio_matematicas = (matematicas * 0.90) + (tareas_matematicas * 0.10)
    promedio_fisica = (fisica * 0.80) + (tareas_fisica * 0.20)
    promedio_quimica = (quimica * 0.85) + (tareas_quimica * 0.15)
    promedio_general = (promedio_matematicas + promedio_fisica + promedio_quimica) / 3
    return promedio_general, promedio_matematicas, promedio_fisica, promedio_quimica
matematicas = float(input("Ingrese la calificación del examen de matemáticas: "))
tareas_matematicas = float(input("Ingrese el promedio de las tareas de matemáticas: "))
fisica = float(input("Ingrese la calificación del examen de física: "))
tareas_fisica = float(input("Ingrese el promedio de las tareas de física: "))
quimica = float(input("Ingrese la calificación del examen de química: "))
tareas_quimica = float(input("Ingrese el promedio de las tareas de química: "))
promedio_general, promedio_matematicas, promedio_fisica, promedio_quimica = calcular_promedio(matematicas, tareas_matematicas, fisica, tareas_fisica, quimica, tareas_quimica)
print("El promedio general del alumno es:", promedio_general)
print("El promedio en matemáticas es:", promedio_matematicas)
print("El promedio en física es:", promedio_fisica)
print("El promedio en química es:", promedio_quimica)"""

#8.	Realice un programa que lea dos números y los imprima en forma ascendente.

"""def imprimir_ascendente(num1, num2):
    if num1 < num2:
        print("Los números en forma ascendente son:", num1, num2)
    else:
        print("Los números en forma ascendente son:", num2, num1)
num1 = float(input("Ingrese el primer número: "))
num2 = float(input("Ingrese el segundo número: "))
imprimir_ascendente(num1, num2)"""


#9.	Hacer un programa que imprima el nombre de 10 artículos, clave, precio original y su precio con descuento. El descuento lo hace en base a la clave, si la clave es 01 el descuento es del 10% y si la clave es 02 el descuento es del 20% (solo existen dos claves)

"""def calcular_descuento(precio, clave):
    if clave == "01":
        descuento = precio * 0.10
    elif clave == "02":
        descuento = precio * 0.20
    else:
        descuento = 0
    precio_con_descuento = precio - descuento
    return precio_con_descuento
articulos = []
for i in range(10):
    nombre = input("Ingrese el nombre del artículo: ")
    clave = input("Ingrese la clave del artículo (01 o 02): ")
    precio = float(input("Ingrese el precio original del artículo: "))
    precio_con_descuento = calcular_descuento(precio, clave)
    articulos.append((nombre, clave, precio, precio_con_descuento))
print("Artículos con descuento:")
for articulo in articulos:
    print("Nombre:", articulo[0], "Clave:", articulo[1], "Precio Original:", articulo[2], "Precio con Descuento:", articulo[3])"""


#10. Crea una tupla para representar las coordenadas de un punto (x, y) en el plano cartesiano. Luego solicita al usuario dos puntos y determina cuál está más cerca del origen (0, 0).

"""import math

def calcular_distancia(x, y):
    return math.hypot(x, y)

x1 = float(input("Ingrese x del primer punto: "))
y1 = float(input("Ingrese y del primer punto: "))
punto1 = (x1, y1)

x2 = float(input("Ingrese x del segundo punto: "))
y2 = float(input("Ingrese y del segundo punto: "))
punto2 = (x2, y2)

distancia1 = calcular_distancia(punto1[0], punto1[1])
distancia2 = calcular_distancia(punto2[0], punto2[1])

if distancia1 < distancia2:
    print("El primer punto está más cerca del origen.")
elif distancia2 < distancia1:
    print("El segundo punto está más cerca del origen.")
else:
    print("Ambos puntos están a la misma distancia del origen.")"""


#11. Dada una tupla con los días de la semana, pide al usuario un número del 1 al 7 y muestra el día correspondiente, debe realizar validaciones si el número no está en el rango.

"""dias_semana = ("Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo")
numero = int(input("Ingrese un número del 1 al 7 para obtener el día de la semana: "))
if 1 <= numero <= 7:
    print("El día correspondiente es:", dias_semana[numero - 1])
else:
    print("Número inválido. Por favor, ingrese un número del 1 al 7.")"""


#12. Dadas dos listas:

#lista1 = [1, 2, 3, 4, 5]
#lista2 = [4, 5, 6, 7, 8]
#Convierte ambas en conjuntos y muestra los elementos comunes (intersección).

"""lista1 = [1, 2, 3, 4, 5]
lista2 = [4, 5, 6, 7, 8]
conjunto1 = set(lista1)
conjunto2 = set(lista2) 
interseccion = conjunto1.intersection(conjunto2)
print("Los elementos comunes entre las dos listas son:", interseccion)"""

#13. Consulte sobre algún paquete interesante en el PyPI instálelo y utilícelo en un programa.  Presente el paquete usado y su utilidad y muestre su aplicación en el programa desarrollado.

"""import emoji

print("===================================")
print("   PROGRAMA USANDO PYPI - EMOJI")
print("===================================")

print(emoji.emojize("Hola :smile:", language='alias'))
print(emoji.emojize("Bienvenido a Python :snake:", language='alias'))
print(emoji.emojize("Python es divertido :rocket:", language='alias'))
print(emoji.emojize("Excelente trabajo :thumbs_up:", language='alias'))
print(emoji.emojize("Fin del programa :white_check_mark:", language='alias'))"""

#14. Jugando con Python
#Piedra papel o tijera:  Debes preguntar al usuario una opción entre piedra, papel o tijera y una vez ingresada su opción se debe mostrar la opción ingresada por el usuario y la obtenida de manera aleatoria por el computador.  El programa debe indicar el ganador con base en las siguientes reglas: Piedra gana a Tijera, Tijera gana a Papel, Papel gana a Piedra.  En caso de empate se debe continuar hasta que haya un ganador.  Utiliza funciones.

#Ahorcado: Debes presentar el siguiente menú al usuario

#1.   Agregar Palabra (solicita una palabra y la agregas a una lista de palabras)
#2.  Configurar (debes preguntar el número de equivocaciones permitidas)
#3.	Jugar
#4.	Salir

#La opción 3 de jugar debe obtener una palabra aleatoriamente de la lista de palabras y presentar en pantalla los espacios de cada letra de la palabra seleccionada.  Por ejemplo, si la palabra es paciencia, se debe mostrar en pantalla así _ _ _ _ _ _ _ _ _  Posteriormente, debe preguntar una letra al usuario y si la letra se encuentra, debe mostrarla en la posición correcta.  Para el caso anterior, si la letra seleccionada es la a, se debería mostrar así
#_ A _ _ _ _ _ _ A En caso de error debe indicar cuantas oportunidades le quedan para adivinar.  El juego termina cuando el usuario llena la palabra antes de terminar sus oportunidades (en ese caso gana) o cuando se terminan sus oportunidades sin llenar la palabra (en ese caso pierde). 
#Al perder o ganar se debe presentar un mensaje indicando cual era la palabra escondida. 
#Usar funciones y gestión de excepciones

"""import random
def jugar_piedra_papel_tijera():

    opciones = ["piedra", "papel", "tijera"]

    print("===== PIEDRA, PAPEL O TIJERA =====")

    while True:

        usuario = input("Elige piedra, papel o tijera: ").lower()

        if usuario not in opciones:
            print("Opción inválida.")
            continue

        computador = random.choice(opciones)

        print("Usuario eligió:", usuario)
        print("Computador eligió:", computador)

        # Empate
        if usuario == computador:
            print("Empate. Se repite la ronda.")
            continue

        # Casos donde gana el usuario
        if (
            (usuario == "piedra" and computador == "tijera") or
            (usuario == "tijera" and computador == "papel") or
            (usuario == "papel" and computador == "piedra")
        ):
            print("¡Ganaste!")
        else:
            print("El computador gana.")

        break

palabras = []
intentos_permitidos = 5


def agregar_palabra():

    try:
        palabra = input("Ingrese una palabra: ").lower()

        if palabra.isalpha():
            palabras.append(palabra)
            print("Palabra agregada correctamente.")
        else:
            print("Solo se permiten letras.")

    except Exception as e:
        print("Error:", e)


def configurar():

    global intentos_permitidos

    try:
        intentos = int(input("Ingrese el número de equivocaciones permitidas: "))

        if intentos > 0:
            intentos_permitidos = intentos
            print("Configuración guardada.")
        else:
            print("Debe ingresar un número mayor que 0.")

    except ValueError:
        print("Debe ingresar un número válido.")


def jugar_ahorcado():

    if len(palabras) == 0:
        print("No hay palabras registradas.")
        return

    palabra = random.choice(palabras)

    letras_adivinadas = []
    intentos = intentos_permitidos

    while intentos > 0:

        # Mostrar palabra oculta
        progreso = ""

        for letra in palabra:
            if letra in letras_adivinadas:
                progreso += letra.upper() + " "
            else:
                progreso += "_ "

        print("Palabra:", progreso)

        # Verificar si ganó
        if "_" not in progreso:
            print("¡Ganaste!")
            print("La palabra era:", palabra)
            return

        # Pedir letra
        try:
            letra_usuario = input("Ingrese una letra: ").lower()

            if len(letra_usuario) != 1 or not letra_usuario.isalpha():
                print("Ingrese solo una letra.")
                continue

            # Verificar letra
            if letra_usuario in palabra:

                if letra_usuario not in letras_adivinadas:
                    letras_adivinadas.append(letra_usuario)
                    print("¡Correcto!")
                else:
                    print("Ya ingresaste esa letra.")

            else:
                intentos -= 1
                print("Incorrecto.")
                print("Intentos restantes:", intentos)

        except Exception as e:
            print("Error:", e)

    print("Perdiste.")
    print("La palabra era:", palabra)

def menu():

    while True:

        print("==============================")
        print("        MENÚ PRINCIPAL")
        print("==============================")
        print("1. Piedra, Papel o Tijera")
        print("2. Agregar Palabra")
        print("3. Configurar Intentos")
        print("4. Jugar Ahorcado")
        print("5. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
             jugar_piedra_papel_tijera()

        elif opcion == "2":
            agregar_palabra()

        elif opcion == "3":
            configurar()

        elif opcion == "4":
            jugar_ahorcado()

        elif opcion == "5":
            print("Programa finalizado.")
            break

        else:
            print("Opción inválida.")


# Ejecutar programa
menu()"""


#15.Desarrolla un programa que permita gestionar el inventario de una tienda por departamentos. El programa debe:
#•	Solicitar al usuario ingresar productos con su nombre, precio y categoría (como valor en una tupla).
#•	Almacenar los productos en un diccionario cuya clave sea el código del producto (formado por las tres primeras letras del nombre y un número consecutivo).
#•	Mostrar el listado de productos agrupados por categoría usando estructuras de control y conjuntos.
#•	Permitir al usuario consultar el producto más caro por categoría.
#•	Calcular el valor total del inventario y el promedio de precios por categoría.

"""
inventario = {}
contador = 1

def agregar_producto():
    global contador
    nombre = input("Ingrese el nombre del producto: ")
    precio = float(input("Ingrese el precio del producto: "))
    categoria = input("Ingrese la categoría del producto: ")
    codigo = nombre[:3].upper() + str(contador)
    inventario[codigo] = (nombre, precio, categoria)
    contador += 1
    print("Producto agregado con código:", codigo)

def mostrar_productos():
    categorias = set()
    for producto in inventario.values():
        categorias.add(producto[2])
    for categoria in categorias:
        print("Categoría:", categoria)
        for codigo, producto in inventario.items():
            if producto[2] == categoria:
                print("Código:", codigo, "Nombre:", producto[0], "Precio:", producto[1])

def producto_mas_caro():
    categorias = set()
    for producto in inventario.values():
        categorias.add(producto[2])
    for categoria in categorias:
        mas_caro = None
        for producto in inventario.values():
            if producto[2] == categoria:
                if mas_caro is None or producto[1] > mas_caro[1]:
                    mas_caro = producto
        print("Producto más caro en categoría", categoria, ":", mas_caro[0], "con precio", mas_caro[1])

def valor_total_inventario():
    total = sum(producto[1] for producto in inventario.values())
    print("Valor total del inventario:", total)

def promedio_precios_por_categoria():
    categorias = set()
    for producto in inventario.values():
        categorias.add(producto[2])
    for categoria in categorias:
        precios = [producto[1] for producto in inventario.values() if producto[2] == categoria]
        promedio = sum(precios) / len(precios) if precios else 0
        print("Promedio de precios en categoría", categoria, ":", promedio)

def menu():
    while True:
        print("===== MENÚ DE INVENTARIO =====")
        print("1. Agregar Producto")
        print("2. Mostrar Productos por Categoría")
        print("3. Consultar Producto Más Caro por Categoría")
        print("4. Calcular Valor Total del Inventario")
        print("5. Calcular Promedio de Precios por Categoría")
        print("6. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            agregar_producto()
        elif opcion == "2":
            mostrar_productos()
        elif opcion == "3":
            producto_mas_caro()
        elif opcion == "4":
            valor_total_inventario()
        elif opcion == "5":
            promedio_precios_por_categoria()
        elif opcion == "6":
            print("Programa finalizado.")
            break
        else:
            print("Opción inválida.")

# Ejecutar programa
menu()
"""


#16. Crea un programa que permita registrar los resultados de una encuesta de satisfacción sobre servicios prestados. El programa debe:

#•	Solicitar el nombre del encuestado y registrar sus respuestas en una lista de tuplas, donde cada tupla contenga: (nombre, edad, servicio_usado, calificación de 1 a 5).
#•	Almacenar los datos en un diccionario donde la clave sea el nombre del servicio y el valor una lista de calificaciones.
#•	Calcular el promedio de satisfacción por servicio.
#•	Identificar los servicios con mejor y peor calificación promedio.
#•	Mostrar cuántos usuarios únicos calificaron cada servicio (usando conjuntos).

"""encuestas = []
servicios = {}

def registrar_encuesta():
    nombre = input("Ingrese el nombre del encuestado: ")
    edad = int(input("Ingrese la edad del encuestado: "))
    servicio_usado = input("Ingrese el servicio usado: ")
    calificacion = int(input("Ingrese la calificación (1 a 5): "))

    if 1 <= calificacion <= 5:
        encuestas.append((nombre, edad, servicio_usado, calificacion))
        if servicio_usado not in servicios:
            servicios[servicio_usado] = []
        servicios[servicio_usado].append(calificacion)
        print("Encuesta registrada.")
    else:
        print("Calificación inválida. Debe ser entre 1 y 5.")

def calcular_promedio_satisfaccion():
    promedios = {}
    for servicio, calificaciones in servicios.items():
        promedios[servicio] = sum(calificaciones) / len(calificaciones)
    return promedios

def identificar_mejor_peor_servicio(promedios):
    mejor_servicio = max(promedios, key=promedios.get)
    peor_servicio = min(promedios, key=promedios.get)
    print("Mejor servicio:", mejor_servicio, "con promedio", promedios[mejor_servicio])
    print("Peor servicio:", peor_servicio, "con promedio", promedios[peor_servicio])

def mostrar_usuarios_unicos():
    for servicio, calificaciones in servicios.items():
        usuarios_unicos = set()
        for encuesta in encuestas:
            if encuesta[2] == servicio:
                usuarios_unicos.add(encuesta[0])
        print("Servicio:", servicio, "Usuarios únicos que calificaron:", len(usuarios_unicos))

def menu():

    while True:
        print("===== MENÚ DE ENCUESTAS =====")
        print("1. Registrar Encuesta")
        print("2. Calcular Promedio de Satisfacción por Servicio")
        print("3. Identificar Mejor y Peor Servicio")
        print("4. Mostrar Usuarios Únicos por Servicio")
        print("5. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            registrar_encuesta()
        elif opcion == "2":
            promedios = calcular_promedio_satisfaccion()
            for servicio, promedio in promedios.items():
                print("Servicio:", servicio, "Promedio de Satisfacción:", promedio)
        elif opcion == "3":
            promedios = calcular_promedio_satisfaccion()
            identificar_mejor_peor_servicio(promedios)
        elif opcion == "4":
            mostrar_usuarios_unicos()
        elif opcion == "5":
            print("Programa finalizado.")
            break
        else:
            print("Opción inválida.")

# Ejecutar programa
menu()"""


#17. Deberás desarrollar un simulador de campeonato de fútbol, donde se gestionen equipos, resultados de partidos, tablas de posiciones y estadísticas básicas.
#Registro de equipos: El usuario debe registrar entre 4 y 8 equipos.
#Cada equipo tendrá:
#•	Un nombre único (validado con un conjunto para evitar duplicados).
#•	Una tupla con los colores representativos (por ejemplo: ("Rojo", "Negro")).
#•	Un diccionario con estadísticas: partidos jugados, ganados, empatados, perdidos, goles a favor, goles en contra y puntos.

#Simulación de partidos:
#•	Se generan enfrentamientos entre todos los equipos (sistema todos contra todos).
#•	Cada partido debe simularse con goles aleatorios (opcionalmente ingresados manualmente).
#•	Actualizar las estadísticas de ambos equipos en un diccionario principal.

#Tabla de posiciones:
#•	Al finalizar cada jornada, se debe mostrar la tabla de posiciones ordenada por puntaje.
#•	En caso de empate en puntos, ordenar por diferencia de goles.
#•	Utiliza una lista de diccionarios o un diccionario anidado para representar la tabla.

#Al final debe permitir mostrar la siguiente información:
#•	Ver el historial de partidos jugados.
#•	Consultar la información de un equipo específico.
#•	Mostrar al equipo campeón (mayor puntaje).
#•	Mostrar el resumen general de estadísticas.

"""import random

equipos = {}          
nombres_equipos = set()  
partidos = []         


def registrar_equipos():

    print("===== REGISTRO DE EQUIPOS =====")

    while len(equipos) < 4 or len(equipos) < 8:

        nombre = input("Ingrese nombre del equipo (o 'fin' para terminar): ").capitalize()

        if nombre.lower() == "fin":
            if len(equipos) >= 4:
                break
            else:
                print("Debes registrar mínimo 4 equipos.")
                continue

        if nombre in nombres_equipos:
            print("Ese equipo ya existe.")
            continue

        colores = input("Ingrese colores (ej: rojo,negro): ").split(",")

        equipos[nombre] = {
            "colores": tuple(colores),
            "PJ": 0,
            "PG": 0,
            "PE": 0,
            "PP": 0,
            "GF": 0,
            "GC": 0,
            "PTS": 0
        }

        nombres_equipos.add(nombre)

        print("Equipo registrado correctamente.\n")



def jugar_partido(equipo1, equipo2):

    goles1 = random.randint(0, 5)
    goles2 = random.randint(0, 5)

    print(f"{equipo1} {goles1} - {goles2} {equipo2}")


    partidos.append((equipo1, goles1, equipo2, goles2))

    equipos[equipo1]["PJ"] += 1
    equipos[equipo2]["PJ"] += 1

    equipos[equipo1]["GF"] += goles1
    equipos[equipo1]["GC"] += goles2

    equipos[equipo2]["GF"] += goles2
    equipos[equipo2]["GC"] += goles1

    if goles1 > goles2:
        equipos[equipo1]["PG"] += 1
        equipos[equipo1]["PTS"] += 3
        equipos[equipo2]["PP"] += 1

    elif goles2 > goles1:
        equipos[equipo2]["PG"] += 1
        equipos[equipo2]["PTS"] += 3
        equipos[equipo1]["PP"] += 1

    else:
        equipos[equipo1]["PE"] += 1
        equipos[equipo2]["PE"] += 1
        equipos[equipo1]["PTS"] += 1
        equipos[equipo2]["PTS"] += 1



def simular_campeonato():

    print("\n===== INICIO DEL CAMPEONATO =====")

    lista = list(equipos.keys())

    for i in range(len(lista)):
        for j in range(i + 1, len(lista)):

            jugar_partido(lista[i], lista[j])



def tabla_posiciones():

    tabla = []

    for nombre, datos in equipos.items():

        dg = datos["GF"] - datos["GC"]

        tabla.append((nombre, datos["PTS"], dg))


    tabla.sort(key=lambda x: (x[1], x[2]), reverse=True)

    print("\n===== TABLA DE POSICIONES =====")

    for i, equipo in enumerate(tabla, 1):
        print(i, equipo[0], "| PTS:", equipo[1], "| DG:", equipo[2])




def ver_partidos():

    print("\n===== HISTORIAL DE PARTIDOS =====")

    for p in partidos:
        print(f"{p[0]} {p[1]} - {p[3]} {p[2]}")


def consultar_equipo():

    nombre = input("Ingrese nombre del equipo: ").capitalize()

    if nombre in equipos:

        print("\n===== INFORMACIÓN DEL EQUIPO =====")
        print("Nombre:", nombre)
        print("Colores:", equipos[nombre]["colores"])
        print("Puntos:", equipos[nombre]["PTS"])
        print("PJ:", equipos[nombre]["PJ"])
        print("PG:", equipos[nombre]["PG"])
        print("PE:", equipos[nombre]["PE"])
        print("PP:", equipos[nombre]["PP"])
        print("GF:", equipos[nombre]["GF"])
        print("GC:", equipos[nombre]["GC"])

    else:
        print("Equipo no encontrado.")



def mostrar_campeon():

    campeon = max(equipos, key=lambda x: equipos[x]["PTS"])

    print("\n🏆 CAMPEÓN DEL TORNEO:", campeon)
    print("Puntos:", equipos[campeon]["PTS"])




def resumen():

    print("\n===== RESUMEN GENERAL =====")

    for nombre, datos in equipos.items():

        print("\nEquipo:", nombre)
        print("PTS:", datos["PTS"])
        print("GF:", datos["GF"])
        print("GC:", datos["GC"])
        print("DG:", datos["GF"] - datos["GC"])



def menu():

    registrar_equipos()

    simular_campeonato()

    while True:

        print("\n==========================")
        print(" CAMPEONATO DE FÚTBOL")
        print("==========================")

        print("1. Ver tabla de posiciones")
        print("2. Ver historial de partidos")
        print("3. Consultar equipo")
        print("4. Ver campeón")
        print("5. Resumen general")
        print("6. Salir")

        op = input("Seleccione opción: ")

        if op == "1":
            tabla_posiciones()

        elif op == "2":
            ver_partidos()

        elif op == "3":
            consultar_equipo()

        elif op == "4":
            mostrar_campeon()

        elif op == "5":
            resumen()

        elif op == "6":
            print("Fin del programa.")
            break

        else:
            print("Opción inválida.")

menu()"""














