from collections import namedtuple

import requests
from auxiliares.urls import url_base


def solicitar(metodo, url, **kwargs):
    """Hace una petición HTTP y devuelve el JSON de la respuesta.
    Si algo falla (red, timeout, código de error) avisa y devuelve None."""
    try:
        respuesta = requests.request(metodo, url, timeout=30, **kwargs)
        respuesta.raise_for_status()
        return respuesta.json() if respuesta.content else None
    except requests.exceptions.RequestException as e:
        print(f'Error de comunicación con la API: {e}')
        return None


def obtener_recurso(nombre):
    """Descarga un recurso completo (users, posts, comments, albums, photos, todos)."""
    datos = solicitar('GET', f'{url_base}/{nombre}')
    return datos if datos is not None else []


Respuesta = namedtuple('Respuesta', 'ok codigo datos error')


def enviar(metodo, url, datos=None):
    """Hace la petición y devuelve una Respuesta. No imprime: eso es de la presentación."""
    try:
        r = requests.request(metodo, url, json=datos, timeout=30)
    except requests.exceptions.Timeout:
        return Respuesta(False, None, None, 'La API tardó demasiado en responder.')
    except requests.exceptions.ConnectionError:
        return Respuesta(False, None, None, 'No hay conexión con la API. Revisa tu internet.')
    except requests.exceptions.RequestException as e:
        return Respuesta(False, None, None, f'Falló la solicitud: {e}')

    if not 200 <= r.status_code < 300:
        mensaje = 'Registro no encontrado.' if r.status_code == 404 else 'La API respondió con un error.'
        return Respuesta(False, r.status_code, None, mensaje)

    try:
        cuerpo = r.json() if r.content else None
    except ValueError:
        return Respuesta(False, r.status_code, None, 'La respuesta no es un JSON válido.')
    return Respuesta(True, r.status_code, cuerpo, None)
