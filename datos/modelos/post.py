from peewee import AutoField, CharField, ForeignKeyField, TextField
from datos.modelos.base import BaseModel
from datos.modelos.user import User


class Post(BaseModel):
    id = AutoField()
    user = ForeignKeyField(User, column_name='user_id', backref='posts', on_delete='CASCADE')
    title = CharField(max_length=255)
    body = TextField(null=True)

    class Meta:
        table_name = 'posts'
