from auxiliares.urls import url_todos
from negocio.cliente_api import enviar


def obtener_todos():
    return enviar('GET', url_todos)


def obtener_todo(id_todo):
    return enviar('GET', f'{url_todos}/{id_todo}')


def crear_todo(datos):
    return enviar('POST', url_todos, datos)


def actualizar_todo(id_todo, datos):
    return enviar('PUT', f'{url_todos}/{id_todo}', {'id': id_todo, **datos})


def eliminar_todo(id_todo):
    return enviar('DELETE', f'{url_todos}/{id_todo}')
