from peewee import AutoField, BooleanField, CharField, ForeignKeyField
from datos.modelos.base import BaseModel
from datos.modelos.user import User


class Todo(BaseModel):
    id = AutoField()
    user = ForeignKeyField(User, column_name='user_id', backref='todos', on_delete='CASCADE')
    title = CharField(max_length=255)
    completed = BooleanField(default=False)

    class Meta:
        table_name = 'todos'
