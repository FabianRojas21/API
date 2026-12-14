from decimal import Decimal

from datos.modelos import (
    bd, Geo, Address, Company, User, Post, Comment, Album, Photo, Todo
)
from negocio.cliente_api import obtener_recurso

# De hijo a padre: es el orden para vaciar sin romper llaves foráneas.
ORDEN_VACIADO = (Comment, Photo, Todo, Post, Album, User, Address, Company, Geo)
TAMANO_LOTE = 500


def _insertar_en_lotes(modelo, filas):
    for inicio in range(0, len(filas), TAMANO_LOTE):
        modelo.insert_many(filas[inicio:inicio + TAMANO_LOTE]).execute()


def _descargar_todo():
    """Descarga los 6 recursos ANTES de tocar la base: si la red falla, no se pierde nada."""
    recursos = {}
    for nombre in ('users', 'posts', 'comments', 'albums', 'photos', 'todos'):
        print(f'Descargando {nombre}...')
        datos = obtener_recurso(nombre)
        if not datos:
            raise RuntimeError(f'No se pudo descargar "{nombre}". No se modificó la base.')
        recursos[nombre] = datos
    return recursos


def _cargar_usuarios(usuarios):
    for u in usuarios:
        a, c = u['address'], u['company']
        geo = Geo.create(lat=Decimal(a['geo']['lat']), lng=Decimal(a['geo']['lng']))
        direccion = Address.create(
            street=a['street'], suite=a['suite'], city=a['city'],
            zipcode=a['zipcode'], geo=geo,
        )
        empresa = Company.create(name=c['name'], catch_phrase=c['catchPhrase'], bs=c['bs'])
        User.create(
            id=u['id'], name=u['name'], username=u['username'], email=u['email'],
            phone=u.get('phone'), website=u.get('website'),
            address=direccion, company=empresa,
        )


def contar_filas():
    return {
        'users': User.select().count(),
        'posts': Post.select().count(),
        'comments': Comment.select().count(),
        'albums': Album.select().count(),
        'photos': Photo.select().count(),
        'todos': Todo.select().count(),
    }


def cargar_todo(reiniciar=False):
    """Copia los datos de JSONPlaceholder a la base local.
    Si ya hay datos, no hace nada salvo que se pida reiniciar=True."""
    bd.connect(reuse_if_open=True)
    try:
        if User.select().count() > 0 and not reiniciar:
            print('La base ya tiene datos. Usa --reiniciar para borrarlos y volver a cargar.')
            return contar_filas()

        recursos = _descargar_todo()

        with bd.atomic():
            for modelo in ORDEN_VACIADO:
                modelo.delete().execute()

            _cargar_usuarios(recursos['users'])
            _insertar_en_lotes(Post, [
                {'id': p['id'], 'user': p['userId'], 'title': p['title'], 'body': p['body']}
                for p in recursos['posts']
            ])
            _insertar_en_lotes(Album, [
                {'id': a['id'], 'user': a['userId'], 'title': a['title']}
                for a in recursos['albums']
            ])
            _insertar_en_lotes(Todo, [
                {'id': t['id'], 'user': t['userId'], 'title': t['title'],
                 'completed': t['completed']}
                for t in recursos['todos']
            ])
            _insertar_en_lotes(Comment, [
                {'id': c['id'], 'post': c['postId'], 'name': c['name'],
                 'email': c['email'], 'body': c['body']}
                for c in recursos['comments']
            ])
            _insertar_en_lotes(Photo, [
                {'id': f['id'], 'album': f['albumId'], 'title': f['title'],
                 'url': f['url'], 'thumbnail_url': f['thumbnailUrl']}
                for f in recursos['photos']
            ])

        resultado = contar_filas()
        print('Carga completa:')
        for tabla, cantidad in resultado.items():
            print(f'  {tabla}: {cantidad}')
        return resultado
    finally:
        if not bd.is_closed():
            bd.close()
