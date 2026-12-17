from flask import Blueprint, render_template, request, redirect, url_for
from models import Product

# Blueprintの作成
product_bp = Blueprint('product', __name__, url_prefix='/products')


@product_bp.route('/')
def list():
    # if Product.select().count() == 0:
    #     Product.create(name="ベンチプレス", calories_per_minute=5.0)
    #     Product.create(name="ランニングマシン", calories_per_minute=8.0)
    #     Product.create(name="フィットネスバイク", calories_per_minute=7.0)
    #     Product.create(name="ストレッチマット", calories_per_minute=2.5)
    #     Product.create(name="サンドバッグ", calories_per_minute=9.0)

    products = Product.select()
    return render_template('product_list.html', title='器具一覧', items=products)


@product_bp.route('/add', methods=['GET', 'POST'])
def add():

    # POSTで送られてきたデータは登録
    if request.method == 'POST':
        name = request.form['name']
        calories_per_minute = request.form['calories_per_minute']
        Product.create(name=name, calories_per_minute=calories_per_minute)
        return redirect(url_for('product.list'))

    return render_template('product_add.html')


@product_bp.route('/edit/<int:product_id>', methods=['GET', 'POST'])
def edit(product_id):
    product = Product.get_or_none(Product.id == product_id)
    if not product:
        return redirect(url_for('product.list'))

    if request.method == 'POST':
        product.name = request.form['name']
        product.calories_per_minute = request.form['calories_per_minute']
        product.save()
        return redirect(url_for('product.list'))

    return render_template('product_edit.html', product=product)
