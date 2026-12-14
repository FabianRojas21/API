from peewee import AutoField, CharField, ForeignKeyField
from datos.modelos.base import BaseModel
from datos.modelos.address import Address
from datos.modelos.company import Company


class User(BaseModel):
    id = AutoField()
    name = CharField(max_length=100)
    username = CharField(max_length=50)
    email = CharField(max_length=150)
    phone = CharField(max_length=50, null=True)
    website = CharField(max_length=100, null=True)
    address = ForeignKeyField(Address, column_name='address_id', backref='users')
    company = ForeignKeyField(Company, column_name='company_id', backref='users')

    class Meta:
        table_name = 'users'
