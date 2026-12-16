from negocio import comments as negocio
from presentacion import utilidades as ui

CAMPOS = [
    ('postId', 'ID del post', 'int'),
    ('name', 'Nombre', 'str'),
    ('email', 'Correo', 'email'),
    ('body', 'Comentario', 'str'),
]


def listar():
    ui.mostrar_lista(negocio.obtener_comments())


def consultar():
    id_comment = ui.pedir_entero('ID del comment: ')
    ui.mostrar_registro(negocio.obtener_comment(id_comment))


def crear():
    datos = ui.pedir_datos(CAMPOS)
    ui.mostrar_resultado(negocio.crear_comment(datos), 'Comment creado')


def actualizar():
    id_comment = ui.pedir_entero('ID del comment a actualizar: ')
    datos = ui.pedir_datos(CAMPOS)
    ui.mostrar_resultado(negocio.actualizar_comment(id_comment, datos), 'Comment actualizado')


def eliminar():
    id_comment = ui.pedir_entero('ID del comment a eliminar: ')
    if ui.confirmar(f'¿Eliminar el comment {id_comment}? (s/n): '):
        ui.mostrar_resultado(negocio.eliminar_comment(id_comment), 'Comment eliminado')


def menu():
    ui.menu_crud('Comments', 'comment', listar, consultar, crear, actualizar, eliminar)
