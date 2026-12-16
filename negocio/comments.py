from auxiliares.urls import url_comments
from negocio.cliente_api import enviar


def obtener_comments():
    return enviar('GET', url_comments)


def obtener_comment(id_comment):
    return enviar('GET', f'{url_comments}/{id_comment}')


def crear_comment(datos):
    return enviar('POST', url_comments, datos)


def actualizar_comment(id_comment, datos):
    return enviar('PUT', f'{url_comments}/{id_comment}', {'id': id_comment, **datos})


def eliminar_comment(id_comment):
    return enviar('DELETE', f'{url_comments}/{id_comment}')
