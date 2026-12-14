from peewee import AutoField, CharField, ForeignKeyField
from datos.modelos.base import BaseModel
from datos.modelos.geo import Geo


class Address(BaseModel):
    id = AutoField()
    street = CharField(max_length=100)
    suite = CharField(max_length=50)
    city = CharField(max_length=100)
    zipcode = CharField(max_length=20)
    geo = ForeignKeyField(Geo, column_name='geo_id', backref='addresses')

    class Meta:
        table_name = 'addresses'
