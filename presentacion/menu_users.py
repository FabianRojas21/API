from negocio import users as negocio
from presentacion import utilidades as ui

CAMPOS = [
    ('name', 'Nombre', 'str'),
    ('username', 'Nombre de usuario', 'str'),
    ('email', 'Correo', 'email'),
    ('phone', 'Teléfono', 'str'),
    ('website', 'Sitio web', 'str'),
    ('address.street', 'Calle', 'str'),
    ('address.suite', 'Depto/Oficina', 'str'),
    ('address.city', 'Ciudad', 'str'),
    ('address.zipcode', 'Código postal', 'str'),
    ('address.geo.lat', 'Latitud', 'float'),
    ('address.geo.lng', 'Longitud', 'float'),
    ('company.name', 'Empresa', 'str'),
    ('company.catchPhrase', 'Eslogan', 'str'),
    ('company.bs', 'Giro', 'str'),
]


def listar():
    ui.mostrar_lista(negocio.obtener_users())


def consultar():
    id_user = ui.pedir_entero('ID del user: ')
    ui.mostrar_registro(negocio.obtener_user(id_user))


def crear():
    datos = ui.pedir_datos(CAMPOS)
    ui.mostrar_resultado(negocio.crear_user(datos), 'User creado')


def actualizar():
    id_user = ui.pedir_entero('ID del user a actualizar: ')
    datos = ui.pedir_datos(CAMPOS)
    ui.mostrar_resultado(negocio.actualizar_user(id_user, datos), 'User actualizado')


def eliminar():
    id_user = ui.pedir_entero('ID del user a eliminar: ')
    if ui.confirmar(f'¿Eliminar el user {id_user}? (s/n): '):
        ui.mostrar_resultado(negocio.eliminar_user(id_user), 'User eliminado')


def menu():
    ui.menu_crud('Users', 'user', listar, consultar, crear, actualizar, eliminar)
