from negocio import albums as negocio
from presentacion import utilidades as ui

CAMPOS = [
    ('userId', 'ID de usuario', 'int'),
    ('title', 'Título', 'str'),
]


def listar():
    ui.mostrar_lista(negocio.obtener_albums())


def consultar():
    id_album = ui.pedir_entero('ID del album: ')
    ui.mostrar_registro(negocio.obtener_album(id_album))


def crear():
    datos = ui.pedir_datos(CAMPOS)
    ui.mostrar_resultado(negocio.crear_album(datos), 'Album creado')


def actualizar():
    id_album = ui.pedir_entero('ID del album a actualizar: ')
    datos = ui.pedir_datos(CAMPOS)
    ui.mostrar_resultado(negocio.actualizar_album(id_album, datos), 'Album actualizado')


def eliminar():
    id_album = ui.pedir_entero('ID del album a eliminar: ')
    if ui.confirmar(f'¿Eliminar el album {id_album}? (s/n): '):
        ui.mostrar_resultado(negocio.eliminar_album(id_album), 'Album eliminado')


def menu():
    ui.menu_crud('Albums', 'album', listar, consultar, crear, actualizar, eliminar)
