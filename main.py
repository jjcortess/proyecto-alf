import sys
import validadores
from constantes import TIEMPO_ESTANDAR, COORD_ESTANDAR, FORMATOS_VALIDOS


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
    

def main():
    if len(sys.argv) < 3:
        exit(1)

    opcion = sys.argv[1]
    fichero = sys.argv[2]

    if opcion == "-normaliza":
        if len(sys.argv) == 3:
            normaliza(fichero, TIEMPO_ESTANDAR, COORD_ESTANDAR)
        elif len(sys.argv) == 5:
            try:
                f1 = int(sys.argv[3])
                f2 = int(sys.argv[4])
            except ValueError:
                exit(1)
            if f1 not in FORMATOS_VALIDOS or f2 not in FORMATOS_VALIDOS:
                exit(1)
            normaliza(fichero,f1,f2)
        else:
            exit(1)

    elif opcion == "-telefono" and len(sys.argv) == 4:
        filtrar_telefono(fichero, sys.argv[3])

    elif opcion == "-nif" and len(sys.argv) == 4:
        filtrar_nif(fichero, sys.argv[3])

    elif opcion == "-intervalo" and len(sys.argv) == 5:
        filtrar_intervalo(fichero, sys.argv[3], sys.argv[4])

    else:
        exit(1)


if __name__ == "__main__":
    main()