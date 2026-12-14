from peewee import AutoField, DecimalField
from datos.modelos.base import BaseModel


class Geo(BaseModel):
    id = AutoField()
    lat = DecimalField(max_digits=10, decimal_places=4)
    lng = DecimalField(max_digits=10, decimal_places=4)

    class Meta:
        table_name = 'geos'
