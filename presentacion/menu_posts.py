from negocio import posts as negocio
from presentacion import utilidades as ui

CAMPOS = [
    ('userId', 'ID de usuario', 'int'),
    ('title', 'Título', 'str'),
    ('body', 'Contenido', 'str'),
]


def listar():
    ui.mostrar_lista(negocio.obtener_posts())


def consultar():
    id_post = ui.pedir_entero('ID del post: ')
    ui.mostrar_registro(negocio.obtener_post(id_post))


def crear():
    datos = ui.pedir_datos(CAMPOS)
    ui.mostrar_resultado(negocio.crear_post(datos), 'Post creado')


def actualizar():
    id_post = ui.pedir_entero('ID del post a actualizar: ')
    datos = ui.pedir_datos(CAMPOS)
    ui.mostrar_resultado(negocio.actualizar_post(id_post, datos), 'Post actualizado')


def eliminar():
    id_post = ui.pedir_entero('ID del post a eliminar: ')
    if ui.confirmar(f'¿Eliminar el post {id_post}? (s/n): '):
        ui.mostrar_resultado(negocio.eliminar_post(id_post), 'Post eliminado')


def menu():
    ui.menu_crud('Posts', 'post', listar, consultar, crear, actualizar, eliminar)
