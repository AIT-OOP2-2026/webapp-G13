from peewee import Model, CharField, DecimalField
from .db import db

class Product(Model):
    name = CharField()
    calories_per_minute = DecimalField()

    class Meta:
        database = db