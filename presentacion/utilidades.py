"""Entrada de datos, validaciones y salida por pantalla."""


def pedir_texto(mensaje):
    while True:
        valor = input(mensaje).strip()
        if valor:
            return valor
        print('El campo no puede estar vacío.')


def pedir_entero(mensaje):
    while True:
        valor = pedir_texto(mensaje)
        if valor.isdecimal() and int(valor) > 0:
            return int(valor)
        print('Debes ingresar un número entero mayor que 0.')


def confirmar(mensaje):
    while True:
        valor = pedir_texto(mensaje).lower()
        if valor in ('s', 'n'):
            return valor == 's'
        print('Responde s o n.')


def _pedir_campo(etiqueta, tipo):
    if tipo == 'int':
        return pedir_entero(f'{etiqueta}: ')
    if tipo == 'bool':
        return confirmar(f'{etiqueta}: ')
    while True:
        valor = pedir_texto(f'{etiqueta}: ')
        if tipo == 'email' and ('@' not in valor or '.' not in valor.split('@')[-1]):
            print('Correo no válido.')
        elif tipo == 'url' and not valor.startswith(('http://', 'https://')):
            print('La URL debe comenzar con http:// o https://')
        elif tipo == 'float':
            try:
                float(valor)
                return valor
            except ValueError:
                print('Debes ingresar un número (usa punto decimal).')
        else:
            return valor


def pedir_datos(campos):
    """Arma el diccionario a enviar. 'address.geo.lat' crea diccionarios anidados."""
    datos = {}
    for clave, etiqueta, tipo in campos:
        *grupos, nombre = clave.split('.')
        destino = datos
        for grupo in grupos:
            destino = destino.setdefault(grupo, {})
        destino[nombre] = _pedir_campo(etiqueta, tipo)
    return datos


def _formatear(valor):
    if isinstance(valor, dict):
        return '{' + ', '.join(f'{k}: {_formatear(v)}' for k, v in valor.items()) + '}'
    return str(valor).replace('\n', ' ')


def _mostrar_error(respuesta):
    codigo = f' (HTTP {respuesta.codigo})' if respuesta.codigo else ''
    print(f'Error{codigo}: {respuesta.error}')


def mostrar_registro(respuesta):
    if not respuesta.ok:
        _mostrar_error(respuesta)
        return
    print(f'\nHTTP {respuesta.codigo}')
    for clave, valor in (respuesta.datos or {}).items():
        print(f'  {clave}: {_formatear(valor)}')


def mostrar_lista(respuesta):
    if not respuesta.ok:
        _mostrar_error(respuesta)
        return
    for registro in respuesta.datos or []:
        print(' | '.join(f'{k}: {_formatear(v)}' for k, v in registro.items()))
    print(f'\nHTTP {respuesta.codigo} - {len(respuesta.datos or [])} registros')


def mostrar_resultado(respuesta, mensaje):
    if not respuesta.ok:
        _mostrar_error(respuesta)
        return
    print(f'\n{mensaje} correctamente (simulado por JSONPlaceholder).')
    mostrar_registro(respuesta)


def menu_crud(titulo, nombre, listar, consultar, crear, actualizar, eliminar):
    opciones = {'1': listar, '2': consultar, '3': crear, '4': actualizar, '5': eliminar}
    while True:
        print(f'\n=== Menú {titulo} ===')
        print(f'1. Consultar todos los {titulo.lower()}')
        print(f'2. Consultar {nombre} por ID')
        print(f'3. Crear {nombre}')
        print(f'4. Actualizar {nombre}')
        print(f'5. Eliminar {nombre}')
        print('0. Regresar al menú principal')
        opcion = input('Opción: ').strip()
        if opcion == '0':
            return
        if opcion in opciones:
            opciones[opcion]()
        else:
            print('Opción no válida.')
