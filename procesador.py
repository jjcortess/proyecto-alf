import validadores


def normaliza(fichero, f1, f2):
    pass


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
    except (OSError, UnicodeDecodeError):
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
    except (OSError, UnicodeDecodeError):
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
    except (OSError, UnicodeDecodeError):
        exit(1)
    
