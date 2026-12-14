from decouple import config
from peewee import MySQLDatabase


def conectar():
    """Crea la conexión a MySQL leyendo las credenciales del archivo .env."""
    return MySQLDatabase(
        config('DB_NAME'),
        user=config('DB_USER'),
        password=config('DB_PASSWORD'),
        host=config('DB_HOST', default='localhost'),
        port=config('DB_PORT', default=3306, cast=int),
        charset='utf8mb4',
    )
