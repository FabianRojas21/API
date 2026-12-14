from peewee import AutoField, CharField, ForeignKeyField, TextField
from datos.modelos.base import BaseModel
from datos.modelos.post import Post


class Comment(BaseModel):
    id = AutoField()
    post = ForeignKeyField(Post, column_name='post_id', backref='comments', on_delete='CASCADE')
    name = CharField(max_length=255)
    email = CharField(max_length=150)
    body = TextField(null=True)

    class Meta:
        table_name = 'comments'
