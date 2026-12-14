from peewee import Model
from datos.conexion import conectar

bd = conectar()


class BaseModel(Model):
    class Meta:
        database = bd
