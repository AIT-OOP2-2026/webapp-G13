from flask import Blueprint, render_template, request, redirect, url_for
from models import Record, User, Product
from datetime import datetime

# Blueprintの作成
record_bp = Blueprint('record', __name__, url_prefix='/records')


@record_bp.route('/')
def list():
    # 記録にはユーザーと器具が必要なので、先に作る（1件もないときだけ）   
    if User.select().count() == 0:
        User.create(name="愛工 太郎", age=19)
        User.create(name="鈴木 花子", age=20)
        User.create(name="佐藤 次郎", age=22)
        User.create(name="田中 三郎", age=35)
        User.create(name="高橋 良子", age=48) 

    if Product.select().count() == 0:
        Product.create(name="ベンチプレス", calories_per_minute=5.0)
        Product.create(name="ランニングマシン", calories_per_minute=8.0)
        Product.create(name="フィットネスバイク", calories_per_minute=7.0)
        Product.create(name="ストレッチマット", calories_per_minute=2.5)
        Product.create(name="サンドバッグ", calories_per_minute=9.0)

    # user=ユーザーのID、product=器具のID（上で作った順に 1, 2, 3, …）
    if Record.select().count() == 0:
        Record.create(user=1, product=2, record_date=datetime(2026, 1, 8), minutes=30)
        Record.create(user=2, product=4, record_date=datetime(2026, 1, 20), minutes=20)
        Record.create(user=1, product=1, record_date=datetime(2026, 2, 5), minutes=25)
        Record.create(user=1, product=2, record_date=datetime(2026, 3, 3), minutes=40)
        Record.create(user=3, product=3, record_date=datetime(2026, 3, 15), minutes=30)
        Record.create(user=4, product=5, record_date=datetime(2026, 3, 28), minutes=15)
        Record.create(user=2, product=2, record_date=datetime(2026, 4, 10), minutes=35)
        Record.create(user=5, product=4, record_date=datetime(2026, 4, 22), minutes=30)
        Record.create(user=1, product=3, record_date=datetime(2026, 5, 2), minutes=45)
        Record.create(user=2, product=1, record_date=datetime(2026, 5, 12), minutes=20)
        Record.create(user=3, product=2, record_date=datetime(2026, 5, 19), minutes=30)
        Record.create(user=4, product=4, record_date=datetime(2026, 5, 30), minutes=25)
        Record.create(user=3, product=5, record_date=datetime(2026, 6, 7), minutes=20)
        Record.create(user=5, product=3, record_date=datetime(2026, 6, 18), minutes=40)
        Record.create(user=1, product=2, record_date=datetime(2026, 7, 1), minutes=50)
        Record.create(user=2, product=3, record_date=datetime(2026, 7, 9), minutes=30)
        Record.create(user=3, product=1, record_date=datetime(2026, 7, 16), minutes=25)
        Record.create(user=4, product=2, record_date=datetime(2026, 7, 23), minutes=35)
        Record.create(user=5, product=4, record_date=datetime(2026, 7, 30), minutes=20)
        Record.create(user=1, product=5, record_date=datetime(2026, 8, 6), minutes=30)
        Record.create(user=4, product=3, record_date=datetime(2026, 8, 25), minutes=45)
        Record.create(user=2, product=2, record_date=datetime(2026, 9, 11), minutes=40)
        Record.create(user=3, product=4, record_date=datetime(2026, 9, 21), minutes=15)
        Record.create(user=5, product=1, record_date=datetime(2026, 9, 29), minutes=20)
        Record.create(user=1, product=1, record_date=datetime(2026, 10, 4), minutes=30)
        Record.create(user=2, product=5, record_date=datetime(2026, 10, 14), minutes=25)
        Record.create(user=3, product=2, record_date=datetime(2026, 10, 24), minutes=35)
        Record.create(user=4, product=3, record_date=datetime(2026, 10, 31), minutes=30)
        Record.create(user=1, product=2, record_date=datetime(2026, 11, 3), minutes=40)
        Record.create(user=5, product=3, record_date=datetime(2026, 11, 17), minutes=35)
        Record.create(user=1, product=3, record_date=datetime(2026, 12, 1), minutes=30)
        Record.create(user=2, product=2, record_date=datetime(2026, 12, 5), minutes=45)
        Record.create(user=3, product=5, record_date=datetime(2026, 12, 8), minutes=20)
        Record.create(user=4, product=1, record_date=datetime(2026, 12, 12), minutes=25)
        Record.create(user=5, product=4, record_date=datetime(2026, 12, 15), minutes=30)

    records = Record.select()
    return render_template('record_list.html', title='記録一覧', items=records)


@record_bp.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        user_id = request.form['user_id']
        product_id = request.form['product_id']
        minutes = request.form['minutes']
        record_date = datetime.now()
        Record.create(user=user_id, product=product_id, record_date=record_date, minutes=minutes)
        return redirect(url_for('record.list'))

    users = User.select()
    products = Product.select()
    return render_template('record_add.html', users=users, products=products)


@record_bp.route('/edit/<int:record_id>', methods=['GET', 'POST'])
def edit(record_id):
    record = Record.get_or_none(Record.id == record_id)
    if not record:
        return redirect(url_for('record.list'))

    if request.method == 'POST':
        record.user = request.form['user_id']
        record.product = request.form['product_id']
        record.minutes = request.form['minutes']
        record.save()
        return redirect(url_for('record.list'))

    users = User.select()
    products = Product.select()
    return render_template('record_edit.html', record=record, users=users, products=products)
