juegos = {
'G001': ['Eclipse Runner', 'PC', 'accion', 'T', True, 'NovaStudio'],
'G002': ['Puzzle Atlas', 'Switch', 'puzzle', 'E', False, 'BrightWorks'],
'G003': ['Sky Legends', 'PS5', 'aventura', 'T', True, 'OrionGames'],
'G004': ['Racing Pulse', 'PC', 'carreras', 'E', True, 'VelocityLab'],
'G005': ['Mystic Farm', 'Switch', 'simulacion', 'E', False, 'GreenSeed'],
'G006': ['Shadow Tactics', 'Xbox', 'estrategia', 'M', False, 'IronGate'],
}

inventario = {
'G001': [9990, 7],
'G002': [19990, 0],
'G003': [42990, 3],
'G004': [14990, 5],
'G005': [17990, 9],
'G006': [39990, 2],
}

def stock_plataforma(plataforma):
    plataforma = input("Ingrese nombre de plataforma: ")
    for plataforma in juegos:
        print(f"Stock disponible: {inventario[-1]}")

def busqueda_precio(p_min, p_max, titulo, codigo):
    while True:
        try:
            p_min = int(input("Ingrese un precio mínimo: "))
            p_max = int(input("Ingrese un precio máximo: "))
        except ValueError:
            print("Debe ingresar valores enteros.")
        if p_min >= 0 and p_min <= p_max:
            print(f"{juegos[titulo, codigo].sort()}")
        else:
            print("No hay juegos en ese rango de precios.")

def buscar_codigo(codigo):
    codigo = input("Ingrese el código a buscar: ")
    if codigo in inventario:
        return True
    else:
        print("El codigo ingresado no existe.")
        return False

def actualizar_precio(codigo, nuevo_precio):
    buscar_codigo(codigo)
    while True:
        if buscar_codigo() == True:
            try:
                nuevo_precio = int(input("Ingrese el nuevo precio: "))
            except ValueError:
                print("Ingrese un entero.")
            inventario.update(inventario[0], nuevo_precio)
            print("Precio actualizado.")
        else:
            print("El código no existe.")
        otro = input("¿Desea actualizar otro precio (s/n)?: ")
        if otro == "s":
            actualizar_precio()
        elif otro == "n":
            break
        else:
            print('Solo se acepta ("s" y "n").')
        
def agregar_codigo(codigo):
    codigo = input("Ingrese un código para el juego a ingresar: ")
    if codigo in juegos or codigo in inventario:
        print("El código ya existe.")
    elif " " in len(codigo[0]) or " " in len(codigo[-1]):
        return False
    else:
        return True

def agregar_titulo(titulo):
    titulo = input("Ingrese el nombre del juego a ingresar: ")
    if " " in len(titulo[0]) or " " in len(titulo[-1]):
        return False
    else:
        return True

def agregar_plataforma(plataforma):
    plataforma = input("Ingrese la plataforma que usa el juego a ingresar: ")
    if " " in len(plataforma[0]) or " " in len(plataforma[-1]):
        return False
    else:
        return True

def agregar_genero(genero):
    genero = input("Ingrese el género del juego a ingresar")
    if " " in len(genero[0]) or " " in len(genero[-1]):
        return False
    else:
        return True

def agregar_clasificacion(clasificacion, clasificacion_usuario):
    clasificacion = "E", "T", "M"
    clasificacion_usuario = input("Ingrese la clasificación del juego a ingresar: ")
    if clasificacion_usuario != clasificacion:
        return False
    else:
        return True
    
def agregar_multiplayer(multiplayer, multiplayer_usuario):
    multiplayer = "s", "n"
    multiplayer_usuario = input("Ingrese si el juego a ingresar es multiplayer (s/n): ").lower()
    if multiplayer_usuario != multiplayer:
        print('Las únicas respuestas válidas son ("s" y "n").')
    elif multiplayer_usuario == "s":
        return True
    elif multiplayer_usuario == "n":
        return False
    
def agregar_editor(editor):
    editor = input("Ingrese la empresa del juego a ingresar: ")
    if " " in len(editor[0]) or " " in len(editor[-1]):
        return False
    else:
        return True

def agregar_precio(precio):
    try:
        precio = input("Ingrese el precio del juego a agregar: ")
    except ValueError:
        print("El precio debe ser un número entero.")
    if precio < 0:
        return False
    else:
        return True

def agregar_stock(stock):
    try:
        stock = input("Ingrese el stock del juego a agregar: ")
    except ValueError:
        print("El stock debe ser un número entero.")
    if stock < 0:
        return False
    else:
        return True

def agregar_juego(codigo, titulo, plataforma, genero, clasificacion, multiplayer, editor, precio, stock):
    juegos.append([codigo, titulo, plataforma, genero, clasificacion, multiplayer, editor])
    inventario.append([codigo, precio, stock])

def eliminar_juego(codigo):
    buscar_codigo(codigo)
    if buscar_codigo() == True:
        juegos.remove([codigo])
        inventario.remove([codigo])
        print("Juego eliminado.")
    else:
        print("El código no existe.")

def leer_opcion():
    while True:
        try:
            opcion = int(input("Ingrese una opción para continuar: "))
            if opcion <= 0 or opcion > 6:
                print("Debe seleccionar una opción válida.")
            else:
                if opcion == 1:
                    stock_plataforma()
                elif opcion == 2:
                    busqueda_precio()
                elif opcion == 3:
                    actualizar_precio()
                elif opcion == 4:
                    agregar_codigo()
                    agregar_titulo()
                    agregar_plataforma()
                    agregar_genero()
                    agregar_clasificacion()
                    agregar_multiplayer()
                    agregar_editor()
                    agregar_precio()
                    agregar_stock()
                    if agregar_codigo()!= True and agregar_juego() != True and agregar_plataforma() != True and agregar_genero() != True and agregar_clasificacion() != True and agregar_multiplayer() != True and agregar_editor() != True and agregar_precio() != True and agregar_stock() != True:
                        agregar_juego()
                    elif agregar_codigo() == False:
                        print("El código no puede estar vacio ni ser solo espacios en blanco.")
                    elif agregar_titulo() == False:
                        print("El nombre no puede estar vacio ni ser solo espacios en blanco.")
                    elif agregar_plataforma() == False:
                        print("La plataforma no puede estar vacia ni ser solo espacios en blanco.")
                    elif agregar_genero() == False:
                        print("El género no puede estar vacio ni ser solo espacios en blanco.")
                    elif agregar_clasificacion() == False:
                        print('Clasificación no válida, opciones válidas ("E", "T", "M").')
                    elif agregar_editor() == False:
                        print("El editor no puede estar vacio ni ser solo espacios en blanco.")
                    elif agregar_precio() == False:
                        print("El precio debe ser mayor a 0.")
                    elif agregar_stock() == False:
                        print("El stock no puedo ser menor a 0.")
                elif opcion == 5:
                    eliminar_juego()
                elif opcion == 6:
                    print("Programa finalizado.")
                    break
                return opcion
        except ValueError:
            print("Debe seleccionar una opción válida.")

def menu_principal():
    print(f"""{"="*14} MENÚ PRINCIPAL {"="*14}
1. Stock por plataforma
2. Búsqueda de juegos por rango de precio
3. Actualizar precio de juego
4. Agregar juego
5. Eliminar juego
6. Salir
{"="*44}""")
    leer_opcion()

menu_principal()