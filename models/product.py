from peewee import Model, CharField, DecimalField, AutoField
from .db import db

class Product(Model):
    id = AutoField()
    name = CharField()
    calories_per_minute = DecimalField()

    class Meta:
        database = db