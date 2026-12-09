'''
Punto de entrada y gestion de argumentos de la aplicacion.

@author: Juan José Cortés Arnaldos, Raúl Sánchez Ayala

Analiza los argumentos recibidos por linea de comandos (sys.argv) e
invoca las operaciones de normalizacion o filtrado correspondientes.

Dependencias:
sys, procesador, constantes
'''

import sys
import procesador
from constantes import TIEMPO_ESTANDAR, COORD_ESTANDAR, FORMATOS_VALIDOS

def main():
    '''
    Procesa los argumentos de la linea de comandos y ejecuta la operacion indicada.

    Soporta las opciones -normaliza (con formatos opcionales f1 y f2),
    -telefono, -nif e -intervalo. Termina con exit(1) si la sintaxis
    o los parametros son incorrectos.

    Devuelve: None.
    '''
    if len(sys.argv) < 3:
        exit(1)

    opcion = sys.argv[1]
    fichero = sys.argv[2]

    if opcion == "-normaliza":
        if len(sys.argv) == 3:
            procesador.normaliza(fichero, TIEMPO_ESTANDAR, COORD_ESTANDAR)
        elif len(sys.argv) == 5:
            try:
                f1 = int(sys.argv[3])
                f2 = int(sys.argv[4])
            except ValueError:
                exit(1)
            if f1 not in FORMATOS_VALIDOS or f2 not in FORMATOS_VALIDOS:
                exit(1)
            procesador.normaliza(fichero,f1,f2)
        else:
            exit(1)

    elif opcion == "-telefono" and len(sys.argv) == 4:
        procesador.filtrar_telefono(fichero, sys.argv[3])

    elif opcion == "-nif" and len(sys.argv) == 4:
        procesador.filtrar_nif(fichero, sys.argv[3])

    elif opcion == "-intervalo" and len(sys.argv) == 5:
        procesador.filtrar_intervalo(fichero, sys.argv[3], sys.argv[4])

    else:
        exit(1)


if __name__ == "__main__":
    main()