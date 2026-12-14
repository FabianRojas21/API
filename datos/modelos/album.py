from peewee import AutoField, CharField, ForeignKeyField
from datos.modelos.base import BaseModel
from datos.modelos.user import User


class Album(BaseModel):
    id = AutoField()
    user = ForeignKeyField(User, column_name='user_id', backref='albums', on_delete='CASCADE')
    title = CharField(max_length=255)

    class Meta:
        table_name = 'albums'
