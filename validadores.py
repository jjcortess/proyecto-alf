'''
Validacion de las lineas de datos y sus campos/formatos..

@author: Juan José Cortés Arnaldos, Raúl Sánchez Ayala

Valida cada uno de los campos de una linea haciendo uso de
las ER definidas en constantes.py y hace las comprobaciones
necesarias (letra del NIF/NIE, años bisiestos,
rangos de coordenadas y paso a listas de datos).

Dependencias:
constantes
'''

import constantes as const


def validar_telefono(campo):
    '''
    Valida un telefono y lo normaliza.

    Parametros: 
    campo (str): cadena con el telefono en el formato deseado sin espacios al principio y al final

    Devuelve str si el telefono es valido y el str es el telefono con el +34 o None si no lo es
    '''

    if const.ER_TLF.fullmatch(campo) is None:
        return None
    limpio = const.ER_LIMPIAR_TLF.sub("", campo)
    return "+34" + limpio


def letra_dni(num):
    '''
    Calcula la letra de control de un DNI o NIE a partir de su numero.

    Precondicion: num debe ser un entero de 8 cifras.
    Devuelve el caracter correspondiente.
    '''
    return const.LETRAS_DNI[num%23]

def validar_nif(campo):
    '''
    Valida un NIF o NIE.

    Comprueba la expresion con ER_NIF, sustituye la letra inicial de los
    NIE y verifica que la letra calculada coincida.

    Parametros:
    campo (str): NIF o NIE a comprobar.

    Devuelve 
    str el mismo campo si es correcto o None si no lo es 
    '''
    coincidencia = const.ER_NIF.fullmatch(campo)

    if coincidencia is not None:
        cuerpo = coincidencia.group("cuerpo")
        letra = coincidencia.group("letra")
    else: 
        return None

    if cuerpo[0] in const.EQUIVALENCIA_NIE:
        cuerpo = const.EQUIVALENCIA_NIE[cuerpo[0]] + cuerpo[1:]

    if letra_dni(int(cuerpo)) == letra:
        return campo
    else:
        return None


def es_bisiesto(anio):
    '''
    Devuelve True si anio es bisiesto y False si no.
    '''
    return (anio%4 == 0 and anio%100 != 0) or (anio%400 == 0)

def fecha_valida(anio, mes, dia):
    '''
    Comprueba si una fecha (anio, mes, dia) es valida.

    Precondiciones: anio, mes, dia son int y asumimos que mes 
    entre 1 y 12 pues ha sido validado por la ER antes

    Devuelve True si la fecha es valida False si no.
    '''

    if anio < 1 or anio > 9999:
        return False

    max_dias = const.DIAS_POR_MES[mes]
    if mes == 2 and es_bisiesto(anio):
        max_dias = 29

    if dia < 1 or dia > max_dias:
        return False

    return True


def validar_tiempo(campo):
    '''
    Valida un tiempo en formato 1, 2 o 3.

    Prueba ER_TIEMPO_F1, ER_TIEMPO_F2 y ER_TIEMPO_F3, 
    y verifica que la fecha sea valida.

    Parametros 
    campo (str): cadena con la fecha y hora a validar.

    Devuelve: list (Lista [anio, mes, dia, hora, minuto, segundo]) de enteros 
    o None el formato o la fecha o el instante no son validos.
    '''
    
    coincidencia = const.ER_TIEMPO_F1.fullmatch(campo)
    if coincidencia is not None:
        anio = int(coincidencia.group("anio"))
        mes = int(coincidencia.group("mes"))
        dia = int(coincidencia.group("dia"))
        hora = int(coincidencia.group("hora"))
        minuto = int(coincidencia.group("minuto"))
        segundo = 0
    else:
        coincidencia = const.ER_TIEMPO_F2.fullmatch(campo)
        if coincidencia is not None:
            anio = int(coincidencia.group("anio"))
            mes = const.MES_A_NUM[coincidencia.group("mes").lower()]
            dia = int(coincidencia.group("dia"))
            hora = int(coincidencia.group("hora"))
            minuto = int(coincidencia.group("minuto"))
            segundo = 0
            ampm = coincidencia.group("ampm").lower()

            if ampm == "am" and hora == 12:
                hora = 0
            elif ampm == "pm" and hora != 12:
                hora = hora + 12
        else:
            coincidencia = const.ER_TIEMPO_F3.fullmatch(campo)
            if coincidencia is None:
                return None
            anio = int(coincidencia.group("anio"))
            mes = int(coincidencia.group("mes"))
            dia = int(coincidencia.group("dia"))
            hora = int(coincidencia.group("hora"))
            minuto = int(coincidencia.group("minuto"))
            segundo = int(coincidencia.group("segundo"))
        
    if not fecha_valida(anio, mes, dia):
        return None

    return [anio,mes,dia,hora,minuto,segundo]

def gms_a_decimal(grados, minutos, segundos, direccion):
    '''
    Convierte una coordenada en grados, minutos y segundos a decimal.

    Le pone el signo negativo si la direccion es negativa (S o W, salvo cuando es 0)

    Parametros: grados(int): grados, en valor absoluto.
    minutos(int): minutos, entre 0 y 59
    segundos(float): segundos con decimales, entre 0<=s<60
    direccion(str): N,S,E,W

    Devuelve: float, el valor de la coordenada en decimales con signo.
    '''
    res = grados+minutos/60 + segundos/3600
    if (res!= 0) and (direccion=="S" or direccion=="W"):
        res = -res
    return res

def validar_coordenadas(campo):
    '''
    Valida una coordenada geografica en formato 1, 2 o 3 y la convierte a decimal.

    Prueba ER_COORD_F1, ER_COORD_F2 y ER_COORD_F3, transforma los formatos
    sexagesimales a decimal mediante gms_a_decimal y verifica que la latitud
    este en [-90, 90] y la longitud en [-180, 180].

    Parametros:
    campo (str): cadena con las coordenadas a validar.

    Devuelve: list (Lista [lat, lon]) de float en formato decimal o None
    si el formato o los rangos geograficos no son validos.
    '''
    coincidencia =const.ER_COORD_F1.fullmatch(campo)
    if coincidencia is not None:
        lat = float(coincidencia.group("lat"))
        lon = float(coincidencia.group("lon"))
    else:
        coincidencia = const.ER_COORD_F2.fullmatch(campo)
        if coincidencia is None:
            coincidencia = const.ER_COORD_F3.fullmatch(campo)
        if coincidencia is None:
            return None

        lat = gms_a_decimal(
            int(coincidencia.group("lat_g")),
            int(coincidencia.group("lat_m")),
            float(coincidencia.group("lat_s")),
            coincidencia.group("lat_dir")
        )
        lon = gms_a_decimal(
            int(coincidencia.group("lon_g")),
            int(coincidencia.group("lon_m")),
            float(coincidencia.group("lon_s")),
            coincidencia.group("lon_dir")
        )

    if lat < -90 or lat > 90 or lon < -180 or lon > 180:
        return None

    return [lat, lon]

def validar_precio(campo):
    '''
    Valida el formato de un precio.

    Comprueba con ER_PRECIO que sea un precio valido.

    Parametros:
    campo (str): cadena con el precio a comprobar.

    Devuelve: str el mismo campo si es correcto o None si no lo es.
    '''
    if const.ER_PRECIO.fullmatch(campo) is None:
        return None
    return campo

def validar_linea(linea):
    '''
    Valida una linea completa del registro de compras y extrae sus campos estructurados.

    Comprueba que la linea no este vacia, que tenga exactamente 6 campos separados
    por punto y coma y que cada uno supere su validacion sintactica y semantica.

    Parametros:
    linea (str): linea leida del fichero de registros.

    Devuelve: list (Lista [tlf, nif, tiempo, coord, prod, precio]) con los datos
    validados y convertidos, o None si la linea o alguno de sus campos es invalido.
    '''
    linea_limpia = linea.strip()
    if not linea_limpia:
        return None

    campos_bruto = linea_limpia.split(';')
    if len(campos_bruto) != 6:
        return None

    campos = []
    for c in campos_bruto:
        campos.append(c.strip())

    #campos = [tlf, nif o nie, tiempo, coord, prod, precio] lista no diccionario

    tlf = validar_telefono(campos[0])
    if tlf is None:
        return None

    nif = validar_nif(campos[1])
    if nif is None:
        return None

    tiempo = validar_tiempo(campos[2])
    if tiempo is None:
        return None

    coord = validar_coordenadas(campos[3])
    if coord is None:
        return None

    prod = campos[4]
    if not prod:
        return None

    precio = validar_precio(campos[5])
    if precio is None:
        return None

    return [tlf, nif, tiempo, coord, prod, precio]
