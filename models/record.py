from peewee import Model, ForeignKeyField, DateTimeField, IntegerField   # ← IntegerField を追加
from .db import db
from .user import User
from .product import Product

class Record(Model):
    user = ForeignKeyField(User, backref='records')
    product = ForeignKeyField(Product, backref='records')
    record_date = DateTimeField()
    minutes = IntegerField(default=0)  # トレーニング時間（分）   ← 追加

    def calories(self):
        """消費カロリー = トレーニング時間（分）× 器具の1分あたりの消費カロリー"""
        return self.minutes * self.product.calories_per_minute

    class Meta:
        database = db