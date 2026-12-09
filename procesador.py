'''
Procesamiento, filtrado y normalizacion de registros de compras.

@author: Juan José Cortés Arnaldos, Raúl Sánchez Ayala

Implementa las operaciones principales de filtrado por telefono, NIF/NIE
e intervalo temporal y la normalizacion completa de ficheros de eventos.

Dependencias:
validadores, constantes
'''

import validadores
import constantes as const

def filtrar_telefono(fichero, telefono):
    '''
    Filtra y muestra las compras realizadas desde un numero de telefono concreto.

    Valida el telefono buscado, lee el fichero linea a linea ignorando las
    entradas invalidas e imprime por pantalla las lineas coincidentes en su
    formato original. Termina con exit(1) si el telefono o el fichero fallan.

    Parametros:
    fichero (str): ruta del fichero de registros a procesar.
    telefono (str): numero de telefono a buscar.

    Devuelve: None (imprime los resultados por salida estandar).
    '''
    telefono = validadores.validar_telefono(telefono.strip())
    if telefono is None:
        exit(1)
    try:
        f = open(fichero, "r", encoding="utf-8")
        for linea in f:
            datos_linea = validadores.validar_linea(linea.strip())
            if datos_linea is None:
                continue
            if datos_linea[0] == telefono:
                print(linea.rstrip("\r\n"))
        f.close()
    except Exception:
        exit(1)

def filtrar_nif(fichero, nif):
    '''
    Filtra y muestra las compras asociadas a un NIF o NIE concreto.

    Valida el DNI/NIE buscado, recorre el fichero ignorando las lineas
    invalidas e imprime por pantalla las entradas coincidentes. Termina
    con exit(1) en caso de error.

    Parametros:
    fichero (str): ruta del fichero de registros a procesar.
    nif (str): DNI o NIE a buscar.

    Devuelve: None (imprime los resultados por salida estandar).
    '''

    nif = validadores.validar_nif(nif.strip())
    if nif is None:
        exit(1)
    try:
        f = open(fichero, "r", encoding="utf-8")
        for linea in f:
            datos_linea = validadores.validar_linea(linea.strip())
            if datos_linea is None:
                continue
            if datos_linea[1] == nif:
                print(linea.rstrip("\r\n"))
        f.close()
    except Exception:
        exit(1)


def filtrar_intervalo(fichero, desde, hasta):
    '''
    Filtra y muestra las compras realizadas dentro de un intervalo temporal.

    Valida los instantes limite, lee el fichero ignorando lineas erróneas e
    imprime las entradas cuya fecha este comprendida entre desde y hasta. 
    Termina con exit(1) si hay error.

    Parametros:
    fichero (str): ruta del fichero de registros a procesar.
    desde (str): instante inicial del intervalo en cualquiera de los 3 formatos.
    hasta (str): instante final del intervalo en cualquiera de los 3 formatos.

    Devuelve: None (imprime los resultados por salida estandar).
    '''

    desde = validadores.validar_tiempo(desde.strip())
    hasta = validadores.validar_tiempo(hasta.strip())
    if desde is None or hasta is None:
        exit(1)

    try:
        f = open(fichero, "r", encoding="utf-8")
        for linea in f:
            datos_linea = validadores.validar_linea(linea.strip())
            if datos_linea is None:
                continue
            if desde <= datos_linea[2] <= hasta:
                print(linea.rstrip("\r\n"))
        f.close()
    except Exception:
        exit(1)

    

def formatear_tiempo(tiempo,f):
    '''
    Formatea una lista de instante temporal segun el codigo de formato indicado.

    Precondiciones:
    tiempo es una lista valida de 6 enteros [anio, mes, dia, hora, minuto, segundo].

    Parametros:
    tiempo (list): lista de enteros representando el instante temporal.
    f (int): codigo de formato de salida (1, 2 o 3).

    Devuelve: str con la fecha y hora formateadas. Termina con exit(1) si f no es valido.
    '''

    anio = tiempo[0]
    mes = tiempo[1]
    dia = tiempo[2]
    hora = tiempo[3]
    minuto = tiempo[4]
    segundo = tiempo[5]

    if f == 1:
        return f"{anio:04d}-{mes:02d}-{dia:02d} {hora:02d}:{minuto:02d}"
    elif f == 2:
        nombre_mes = const.NUM_A_MES[mes]
        if hora == 0:
            hora_ampm = 12
            ampm = "AM"
        elif hora<12:
            hora_ampm = hora
            ampm = "AM"
        elif hora == 12:
            hora_ampm = 12
            ampm = "PM"
        else:
            hora_ampm = hora-12
            ampm = "PM"
        return f"{nombre_mes} {dia}, {anio} {hora_ampm}:{minuto:02d} {ampm}"

    elif f == 3: 
        return f"{hora:02d}:{minuto:02d}:{segundo:02d} {dia:02d}/{mes:02d}/{anio:04d}"
    else: 
        exit(1)


def dec_a_gms(ang, ne, sw):
    '''
    Convierte un angulo en grados decimales a grados, minutos, segundos y orientacion.

    Parametros:
    ang (float): valor angular en formato decimal con signo.
    ne (str): letra de direccion ("N" o "E").
    sw (str): letra de direccion ("S" o "W").

    Devuelve: list [grados, minutos, segundos, direcc] con tipos [int, int, float, str].
    '''
    if ang < 0:
        direcc = sw
    else: 
        direcc = ne

    vabs = abs(ang)
    grados = int(vabs)
    resto = (vabs - grados) * 60
    minutos = int(resto)
    segundos = round((resto - minutos) * 60, 4)

    return [grados, minutos, segundos, direcc]


def formatear_coord(coord, f):
    '''
    Formatea una pareja de coordenadas decimales segun el codigo de formato indicado.

    Precondiciones:
    coord es una lista valida [lat, lon] de dos valores float en rango geografico.

    Parametros:
    coord (list): lista de dos reales [latitud, longitud] en decimal.
    f (int): codigo de formato de salida (1: Decimal, 2: Sexagesimal, 3: GPS).

    Devuelve: str con las coordenadas formateadas. Termina con exit(1) si f no es valido.
    '''
    lat = coord[0]
    long= coord[1]

    if f == 1:
        return f"{lat}, {long}"

    lat_gms = dec_a_gms(lat, "N", "S")
    long_gms = dec_a_gms(long, "E", "W")

    if f == 2:
        return f"{lat_gms[0]}° {lat_gms[1]}' {lat_gms[2]:.4f}\" {lat_gms[3]}, {long_gms[0]}° {long_gms[1]}' {long_gms[2]:.4f}\" {long_gms[3]}"
    elif f == 3:
        return f"{lat_gms[0]:03d}{lat_gms[1]:02d}{lat_gms[2]:07.4f}{lat_gms[3]}{long_gms[0]:03d}{long_gms[1]:02d}{long_gms[2]:07.4f}{long_gms[3]}"
    else:
        exit(1)


def normaliza(fichero, f1, f2):
    '''
    Normaliza todos los registros validos de un fichero y los muestra por pantalla.

    Lee el fichero linea a linea descartando las entradas invalidas, formatea el
    telefono, aplica los formatos f1 y f2 a tiempo y coordenadas respectivamente 
    e imprime cada registro separado por " ; ". Termina con exit(1) si ocurre un 
    error al abrir o leer el fichero.

    Parametros:
    fichero (str): ruta del fichero de registros a normalizar.
    f1 (int): codigo de formato de salida para los instantes temporales (1, 2 o 3).
    f2 (int): codigo de formato de salida para las coordenadas geograficas (1, 2 o 3).

    Devuelve: None (imprime las lineas normalizadas por salida estandar).
    '''
    try:
        f = open(fichero, "r", encoding="utf-8")
        for linea in f:
            lista = validadores.validar_linea(linea)
            if lista is None:
                continue

            tlf = lista[0]
            nif = lista[1]
            tiempo = formatear_tiempo(lista[2], f1)
            coord = formatear_coord(lista[3], f2)
            prod = lista[4]
            precio = lista[5]

            print(f"{tlf} ; {nif} ; {tiempo} ; {coord} ; {prod} ; {precio}")
        f.close()
    except Exception:
        exit(1)

