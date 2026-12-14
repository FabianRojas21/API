from peewee import AutoField, CharField, ForeignKeyField
from datos.modelos.base import BaseModel
from datos.modelos.album import Album


class Photo(BaseModel):
    id = AutoField()
    album = ForeignKeyField(Album, column_name='album_id', backref='photos', on_delete='CASCADE')
    title = CharField(max_length=255)
    url = CharField(max_length=255)
    thumbnail_url = CharField(max_length=255)

    class Meta:
        table_name = 'photos'
