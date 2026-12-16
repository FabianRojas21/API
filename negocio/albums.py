from auxiliares.urls import url_albums
from negocio.cliente_api import enviar


def obtener_albums():
    return enviar('GET', url_albums)


def obtener_album(id_album):
    return enviar('GET', f'{url_albums}/{id_album}')


def crear_album(datos):
    return enviar('POST', url_albums, datos)


def actualizar_album(id_album, datos):
    return enviar('PUT', f'{url_albums}/{id_album}', {'id': id_album, **datos})


def eliminar_album(id_album):
    return enviar('DELETE', f'{url_albums}/{id_album}')
