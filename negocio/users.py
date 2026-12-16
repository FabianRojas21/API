from auxiliares.urls import url_users
from negocio.cliente_api import enviar


def obtener_users():
    return enviar('GET', url_users)


def obtener_user(id_user):
    return enviar('GET', f'{url_users}/{id_user}')


def crear_user(datos):
    return enviar('POST', url_users, datos)


def actualizar_user(id_user, datos):
    return enviar('PUT', f'{url_users}/{id_user}', {'id': id_user, **datos})


def eliminar_user(id_user):
    return enviar('DELETE', f'{url_users}/{id_user}')
