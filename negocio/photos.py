from auxiliares.urls import url_photos
from negocio.cliente_api import enviar


def obtener_photos():
    return enviar('GET', url_photos)


def obtener_photo(id_photo):
    return enviar('GET', f'{url_photos}/{id_photo}')


def crear_photo(datos):
    return enviar('POST', url_photos, datos)


def actualizar_photo(id_photo, datos):
    return enviar('PUT', f'{url_photos}/{id_photo}', {'id': id_photo, **datos})


def eliminar_photo(id_photo):
    return enviar('DELETE', f'{url_photos}/{id_photo}')
