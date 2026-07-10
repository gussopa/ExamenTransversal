peliculasDict = {
    "P101" : ["Luz de otoño", "drama", 110 , "B", "Español",False],
    "P102" : ["Noche de neon","accion",125,"C","Ingles",True]
}
carteleraDict = {
    "P101" : [5990,40],
    "P102" : [7990,0]
}

#---// Checklists

clasificaciones = [
    "A","B","C"
]

respuestasBooleanas = [
    "s","n"
]

#-- // Visualizadores
def visualizarMenu():
    print("")
    print(" -- | • | CineMax | Administrador de carteleras & peliculas | // V.0.0 | • | --")
    print("")
    print("------ // MENU PRINCIPAL //")
    print(" -→  [ 1 ] | Cupos por Genero ")
    print(" -→  [ 2 ] | Busqueda de peliculas por rango de precio ")
    print(" -→  [ 3 ] | Actualizar precio de pelicula ")
    print(" -→  [ 4 ] | Agregar pelicula ")
    print(" -→  [ 5 ] | Eliminar Pelicula ")
    print(" -→  [ 6 ] | Salir ")
    print("")

def visualizarLista(lista:list):
    contador = 0
    for v in lista:
        contador = contador + 1
        print(f" [{contador}] | {v}")

def visualizarPeliculas(peliculas:dict):
    for i,v in peliculas.items():
        print(f"[{i}] - | {v[0]}")

#-- // Validaciones
def validarTexto(titulo:str):
    return titulo.strip() != ""

def validarDuracionMinutos(duracion:int):
    return duracion > 0

def validarClasificacion(clasificacion:str):
    return clasificacion.upper() in clasificaciones

def validar3D(opcion:str):
    return opcion.lower() in respuestasBooleanas

def validarPrecio(precio:int):
    return precio > 0

def validarCupos(cupos:int):
    return cupos >= 0

def validarOpcion(opc:int):
    return opc < 0 and opc > 6

def validarEnRango(numero,min,max):
    return numero >= min and numero <= max

def buscarCodigo(cartelera:dict,codigo):
    return codigo in cartelera

#-- // Lectores

def leerOpc():
    while True:
        try:
            opc = int(input("- | Seleccione Opcion: "))

            if validarOpcion(opc):
                raise ValueError("Debe selecionar una opcion valida... || Intente nuevamente ")
            else:
                break

        except ValueError as e:
            print(f"- | [ERROR] | {e}")
    return opc

def leerTexto(textoDeOpcion:str):
    while True:
        try:
            opc = input(f"{textoDeOpcion}: ")

            if not validarTexto(opc):
                raise NameError("El texto esta en blanco o es solo espacios... || Intente nuevamente ")
            else:
                break

        except NameError as e:
            print(f"- | [ERROR] | {e}")
    return opc

def leerClasificacion(listaClasificaciones:list):
    while True:
        try:
            print(" | CLASIFICACIONES DISPONIBLES |")
            visualizarLista(listaClasificaciones)
            print("")

            clas = input(" - | Seleccionar Clasificacion: ")

            if validarClasificacion(clas):
                break
            else:
                raise NameError(" Clasificacion no existe... || Intente nuevamente")

        except NameError as e:
            print(f"- | [ERROR] | {e}")
    return clas

def leerEs3D():
    bol = False
    while True:
        try:

            opc = input(" - | Es 3D? | n / s |: ")

            if validar3D(opc):
                if opc.lower() == "n":
                    bol = False
                elif opc.lower() == "s":
                    bol = True

                break
            else:
                raise NameError(" Responda usando [n] (No), [s] (Si)... || Intente nuevamente")

        except NameError as e:
            print(f"- | [ERROR] | {e}")
    return bol

def leerBooleano(textoOpcion:str):
    bol = False
    while True:
        try:

            opc = input(f" -  {textoOpcion} | n / s |: ")

            if validar3D(opc):
                if opc.lower() == "n":
                    bol = False
                elif opc.lower() == "s":
                    bol = True
                break
            else:
                raise NameError(" Responda usando [n] (No), [s] (Si)... || Intente nuevamente")

        except NameError as e:
            print(f"- | [ERROR] | {e}")
    return bol


def leerDuracion():
    while True:
        try:
         
            mins = int(input(" - | Duracion en minutos de la pelicula: "))

            if validarDuracionMinutos(mins):
                break
            else:
                raise ValueError(" Minutos negativos o en decimales... || Intente nuevamente")

        except ValueError as e:
            print(f"- | [ERROR] | {e}")
    return mins

def leerPrecio():
    while True:
        try:
            precio = int(input(" - | Precio: "))

            if validarPrecio(precio):
                break
            else:
                raise ValueError("Precio menor a 0 o invalido...")

        except ValueError as e:
            print(f"- | [ERROR] | {e} || Intente nuevamente")
    return precio

def leerCupos():
    while True:
        try:
            cupos = int(input(" - | Cupos: "))

            if validarCupos(cupos):
                break
            else:
                raise ValueError("Cupos menor a 0...")

        except ValueError as e:
            print(f"- | [ERROR] | {e} || Intente nuevamente")
    return cupos

def leerCodigo(cartelera:dict):
    while True:
            try:
                codigo = input("- | Inserte Codigo: ")

                if buscarCodigo(cartelera,codigo) or not validarTexto(codigo):
                    raise ValueError("Codigo ya existente o esta compuesto por espacios blancos")
                else:
                    break

            except ValueError as e:
                print(f"- | [ERROR] | {e} | Intente nuevamente")
    return codigo

#--// Main
def cupos_genero(cartelera,peliculas,genero:str):
    totalCupos = 0
    for id,lista in peliculas.items():
        if genero.lower() in lista:
            totalCupos =+ cartelera[id][1]

    if totalCupos > 0:
        print(f" - | Se encontraron [{totalCupos}] cupos para el genero [{genero.lower()}]...")
    else:
        print(" No hay cupos")

def busqueda_precio(peliculas:dict,cartelera:dict,pMinimo,pMaximo):
    encontrados = 0

    listaDeEncontrados = []

    for id,lista in cartelera.items():
        
        perfilPrecio = lista[0]
        perfilCupo = lista[1]

        if perfilCupo > 0 and validarEnRango(perfilPrecio,pMinimo,pMaximo):
            encontrados =+ 1
            
            
            busquedaID = f"{peliculas[id][0]}-{id}"
            listaDeEncontrados.append(busquedaID)
    
    if encontrados < 0:
        print(" -  | No hay peliculas en ese rango de precios")
    else:
        visualizarLista(listaDeEncontrados)

    print("")

def actualizar_precio(cartelera:dict):
    while True:
        try:
            codigo = leerTexto("Inserte Codigo")
            codigo = codigo.upper()
            
            if buscarCodigo(cartelera,codigo):
                nuevoPrecio = leerPrecio()

                print(f"- | Precio de {codigo} cambiado | ${cartelera[codigo][0]} --> ${nuevoPrecio}")
                cartelera[codigo][0] = nuevoPrecio
                
                continuar = leerBooleano("Desea actualizar otro precio")

                if not continuar:
                    break

            else:
                raise NameError(" - | Codigo no encontrado")
                

        except NameError as e:
            print(f"- | [ERROR] | {e} | Intente nuevamente")

def agregar_pelicula(cartelera,pelicula,codigo,titulo,genero,duracion,clasificacion,idioma,es_3d,precio,cupos):
    pelicula[codigo] = [titulo,genero,duracion,clasificacion,idioma,es_3d]
    cartelera[codigo] = [precio,cupos]

    precio(f" - | Nueva pelicula y cartelera agregada: {titulo}-{codigo}")
    precio("")

def elimina_pelicula(cartelera:dict,peliculas:dict,codigo):
    if buscarCodigo(codigo):
        print(f" - | Se elimino [{codigo}] | Pelicula y cartelera eliminada...")
        cartelera.pop(codigo)
        peliculas.pop(codigo)
        print("")
        print(" - | Lista de peliculas actualizada...")
        visualizarPeliculas(peliculas)
        return True
    else:
        print(" - | Codigo/Pelicula no existente")
        return False


#-- Menu

while True:
    print("")
    visualizarMenu()

    opc = leerOpc()

    if opc == 1:
        print("")
        print(" [ • ] Cupos por genero de pelicula -- ")
        genero = leerTexto("Inserte genero de la pelicula:")
        cupos_genero(genero)
    elif opc == 2:
        print("")
        print(" [ • ] Busqueda de peliculas por rango de precio -- ")
        
        precioMin = 0
        precioMax = 0

        while True:
            try:
                precio = int(input(" - | Ingrese precio minimo: "))

                if precio >= 0:
                    precioMin = precio
                    break
                else:
                    raise ValueError("El precio no es un entero o es menor a 0...")

            except ValueError as e:
                print(f"- | [ERROR] | {e} | Intente nuevamente")

        while True:
            try:
                precio = int(input(" - | Ingrese precio maximo: "))
                
                if precio <= precioMin:
                    raise ValueError(" El precio maximo supera al precio minimo...")
                else:
                    precioMax = precio
                    break 

            except ValueError as e:
                print(f"- | [ERROR] | {e} | Intente nuevamente")

        print(f" Iniciando busqueda... | Precio min: {precioMin}  / Precio max: {precioMax} | ...")
        busqueda_precio(peliculasDict,carteleraDict,precioMin,precioMax)


    elif opc == 3:
        print("")
        print(" [ • ] Actualizar precio de peliculas -- ")

        if actualizar_precio(carteleraDict):
            print(" - | Precio Actualizado")
        else:
            print(" - | El codigo no existe")

    elif opc == 4:
        print("")
        print(" [ • ] Añadir pelicula al catalogo -- ")

        
        codigo = leerCodigo(carteleraDict)
        titulo = leerTexto("- | Inserte Titulo:")
        genero = leerTexto("- | Inserte Genero:")
        duracion = leerDuracion()
        clasificacion = leerClasificacion(clasificaciones)
        idioma = leerTexto("- | Inserte Idioma:")
        es3D = leerEs3D()
        precio = leerPrecio()
        cupos = leerCupos()

        precio("--// PROCESANDO DATOS...")
        agregar_pelicula(carteleraDict,peliculasDict,codigo,titulo,genero,duracion,clasificacion,idioma,es3D,precio,cupos)
        
        


    elif opc == 5:
        print("")
        print(" [ • ] Eliminar pelicula del catalogo -- ")

        codigo = leerCodigo(carteleraDict)

        if elimina_pelicula(carteleraDict,peliculasDict,codigo):
            print("- | Pelicula eliminada")
        else:
            precio("- | Codigo inexistente")

    elif opc == 6:
        print("--// Saliendo del programa...")
        break

print("--// Programa Finalizado...")