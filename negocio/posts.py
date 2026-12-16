from auxiliares.urls import url_posts
from negocio.cliente_api import enviar


def obtener_posts():
    return enviar('GET', url_posts)


def obtener_post(id_post):
    return enviar('GET', f'{url_posts}/{id_post}')


def crear_post(datos):
    return enviar('POST', url_posts, datos)


def actualizar_post(id_post, datos):
    return enviar('PUT', f'{url_posts}/{id_post}', {'id': id_post, **datos})


def eliminar_post(id_post):
    return enviar('DELETE', f'{url_posts}/{id_post}')
