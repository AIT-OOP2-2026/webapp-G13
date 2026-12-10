from flask import Blueprint, render_template, request, redirect, url_for
from models import Record, User, Product
from datetime import datetime

# Blueprintの作成
record_bp = Blueprint('record', __name__, url_prefix='/records')


@record_bp.route('/')
def list():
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