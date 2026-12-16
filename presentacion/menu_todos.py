from negocio import todos as negocio
from presentacion import utilidades as ui

CAMPOS = [
    ('userId', 'ID de usuario', 'int'),
    ('title', 'Título', 'str'),
    ('completed', '¿Completada? (s/n)', 'bool'),
]


def listar():
    ui.mostrar_lista(negocio.obtener_todos())


def consultar():
    id_todo = ui.pedir_entero('ID del todo: ')
    ui.mostrar_registro(negocio.obtener_todo(id_todo))


def crear():
    datos = ui.pedir_datos(CAMPOS)
    ui.mostrar_resultado(negocio.crear_todo(datos), 'Todo creado')


def actualizar():
    id_todo = ui.pedir_entero('ID del todo a actualizar: ')
    datos = ui.pedir_datos(CAMPOS)
    ui.mostrar_resultado(negocio.actualizar_todo(id_todo, datos), 'Todo actualizado')


def eliminar():
    id_todo = ui.pedir_entero('ID del todo a eliminar: ')
    if ui.confirmar(f'¿Eliminar el todo {id_todo}? (s/n): '):
        ui.mostrar_resultado(negocio.eliminar_todo(id_todo), 'Todo eliminado')


def menu():
    ui.menu_crud('Todos', 'todo', listar, consultar, crear, actualizar, eliminar)
