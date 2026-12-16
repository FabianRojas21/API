from presentacion import (
    menu_albums, menu_comments, menu_photos, menu_posts, menu_todos, menu_users
)

MENUS = {
    '1': ('Posts', menu_posts.menu),
    '2': ('Comments', menu_comments.menu),
    '3': ('Albums', menu_albums.menu),
    '4': ('Photos', menu_photos.menu),
    '5': ('Todos', menu_todos.menu),
    '6': ('Users', menu_users.menu),
}


def main():
    while True:
        print('\n===== Menú principal =====')
        for numero, (nombre, _) in MENUS.items():
            print(f'{numero}. {nombre}')
        print('0. Salir')
        opcion = input('Opción: ').strip()
        if opcion == '0':
            break
        if opcion in MENUS:
            MENUS[opcion][1]()
        else:
            print('Opción no válida.')


if __name__ == '__main__':
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print()
    print('Programa finalizado.')
