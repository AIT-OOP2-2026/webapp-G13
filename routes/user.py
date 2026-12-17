from flask import Blueprint, render_template, request, redirect, url_for
from peewee import IntegrityError

from models import User
from models.db import db

# Blueprintの作成
user_bp = Blueprint('user', __name__, url_prefix='/users')


def _remove_legacy_measurement_columns():
    columns = {
        row[1] for row in db.execute_sql('PRAGMA table_info("user")').fetchall()
    }
    for column in ('height', 'weight'):
        if column in columns:
            db.execute_sql(f'ALTER TABLE "user" DROP COLUMN "{column}"')


def _validate_user_form(include_id=False):
    name = request.form.get('name', '').strip()
    age_value = request.form.get('age', '').strip()
    errors = []
    user_data = {}

    if include_id:
        try:
            user_id = int(request.form.get('id', '').strip())
            if user_id <= 0:
                raise ValueError
            user_data['id'] = user_id
        except ValueError:
            errors.append('IDは1以上の整数で入力してください。')

    if not name:
        errors.append('名前を入力してください（空白のみは登録できません）。')
    else:
        user_data['name'] = name

    try:
        age = int(age_value)
        user_data['age'] = age
    except ValueError:
        errors.append('年齢は整数で入力してください。')

    return user_data, errors


@user_bp.route('/')
def list():
    # if User.select().count() == 0:
    #     User.create(name="愛工 太郎", age=19)
    #     User.create(name="鈴木 花子", age=20)
    #     User.create(name="佐藤 次郎", age=22)
    #     User.create(name="田中 三郎", age=35)
    #     User.create(name="高橋 良子", age=48)

    users = User.select()
    return render_template('user_list.html', title='ユーザー一覧', items=users)


@user_bp.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        user_data, errors = _validate_user_form(include_id=True)
        if not errors and User.get_or_none(User.id == user_data['id']):
            errors.append('このIDはすでに使用されています。別のIDを入力してください。')
        if not errors:
            _remove_legacy_measurement_columns()
            try:
                User.create(**user_data)
                return redirect(url_for('user.list'))
            except IntegrityError:
                if User.get_or_none(User.id == user_data['id']):
                    errors.append(
                        'このIDはすでに使用されています。別のIDを入力してください。'
                    )
                else:
                    raise
        return render_template('user_add.html', errors=errors, form_data=request.form)

    return render_template('user_add.html', form_data={})


@user_bp.route('/edit/<int:user_id>', methods=['GET', 'POST'])
def edit(user_id):
    user = User.get_or_none(User.id == user_id)
    if not user:
        return redirect(url_for('user.list'))

    if request.method == 'POST':
        user_data, errors = _validate_user_form()
        if not errors:
            user.name = user_data['name']
            user.age = user_data['age']
            user.save()
            return redirect(url_for('user.list'))
        return render_template(
            'user_edit.html',
            user=user,
            errors=errors,
            form_data=request.form,
        )

    return render_template(
        'user_edit.html',
        user=user,
        form_data={'name': user.name, 'age': user.age},
    )
