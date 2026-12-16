from negocio import photos as negocio
from presentacion import utilidades as ui

CAMPOS = [
    ('albumId', 'ID del álbum', 'int'),
    ('title', 'Título', 'str'),
    ('url', 'URL de la foto', 'url'),
    ('thumbnailUrl', 'URL de la miniatura', 'url'),
]


def listar():
    ui.mostrar_lista(negocio.obtener_photos())


def consultar():
    id_photo = ui.pedir_entero('ID del photo: ')
    ui.mostrar_registro(negocio.obtener_photo(id_photo))


def crear():
    datos = ui.pedir_datos(CAMPOS)
    ui.mostrar_resultado(negocio.crear_photo(datos), 'Photo creado')


def actualizar():
    id_photo = ui.pedir_entero('ID del photo a actualizar: ')
    datos = ui.pedir_datos(CAMPOS)
    ui.mostrar_resultado(negocio.actualizar_photo(id_photo, datos), 'Photo actualizado')


def eliminar():
    id_photo = ui.pedir_entero('ID del photo a eliminar: ')
    if ui.confirmar(f'¿Eliminar el photo {id_photo}? (s/n): '):
        ui.mostrar_resultado(negocio.eliminar_photo(id_photo), 'Photo eliminado')


def menu():
    ui.menu_crud('Photos', 'photo', listar, consultar, crear, actualizar, eliminar)
