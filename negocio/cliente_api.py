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
