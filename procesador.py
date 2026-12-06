import validadores
import constantes as const

def filtrar_telefono(fichero, telefono):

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
    if ang < 0:
        direcc = ne
    else: 
        direcc = sw

    vabs = abs(ang)
    grados = int(vabs)
    resto = (vabs - grados) * 60
    minutos = int(resto)
    segundos = round((resto - minutos) * 60, 4)

    if segundos >= 60.0:
        segundos = 0
        minutos = minutos+1
    if minutos >= 60.0: 
        minutos = 0
        grados = grados+1

    return [grados, minutos, segundos, direcc]


def formatear_coord(coord, f):
    lat = coord[0]
    long= coord[1]

    if f == 1:
        if lat == 0:
            lat = 0.0
        if long == 0: 
            long = 0.0

        return f"{lat},{long}"

    lat_gms = dec_a_gms(lat, "N", "S")
    long_gms = dec_a_gms(long, "E", "W")

    if f == 2:
        return f"{lat_gms[0]}° {lat_gms[1]}' {lat_gms[2]:.4f}\" {lat_gms[3]}, {long_gms[0]}° {long_gms[1]}' {long_gms[2]:.4f}\" {long_gms[3]}"
    elif f == 3:
        return f"{lat_gms[0]:03d}{lat_gms[1]:02d}{lat_gms[2]:07.4f}{lat_gms[3]}{long_gms[0]:03d}{long_gms[1]:02d}{long_gms[2]:07.4f}{long_gms[3]}"
    else:
        exit(1)


def normaliza(fichero, f1, f2):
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

