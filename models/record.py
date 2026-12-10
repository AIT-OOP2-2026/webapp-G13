from peewee import Model, ForeignKeyField, DateTimeField
from .db import db
from .user import User
from .product import Product

class Record(Model):
    user = ForeignKeyField(User, backref='records')
    product = ForeignKeyField(Product, backref='records')
    record_date = DateTimeField()

    class Meta:
        database = db
