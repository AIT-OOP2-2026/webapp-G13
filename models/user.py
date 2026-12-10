from peewee import Model, AutoField, CharField, IntegerField
from .db import db

class User(Model):
    id = AutoField()
    name = CharField()
    age = IntegerField()

    class Meta:
        database = db