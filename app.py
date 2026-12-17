from flask import Flask, render_template
from models import initialize_database, Product, Record
from routes import blueprints

from datetime import datetime
from models import Record

app = Flask(__name__)

# データベースの初期化
initialize_database()

# 各Blueprintをアプリケーションに登録
for blueprint in blueprints:
    app.register_blueprint(blueprint)

# ホームページのルート
@app.route('/')
def index():
    return render_template(
        'index.html',
        monthly_users=users_by_month(),
        usage_times=get_product_usage()
    )

# 過去12か月の月別利用者数を取得する関数
def users_by_month():
    """過去12か月の月別利用者数（同じ人は、1か月に何回記録しても1人と数える）"""
    now = datetime.now()

    # 1. 過去12か月の「年/月」のリストを作る（古い月から順に）
    months = []
    year = now.year
    month = now.month
    for _ in range(12):
        months.insert(0, f"{year}/{month:02d}")
        month -= 1
        if month == 0:
            year -= 1
            month = 12

    # 2. 月ごとに、記録したユーザーのIDを集める（set なので同じIDは1つにまとまる）
    #users_in_month = {key: set() for key in months}
    count_in_month = {key: set() for key in months}
    for record in Record.select():
        key = f"{record.record_date.year}/{record.record_date.month:02d}"
        if key in count_in_month:
            count_in_month[key].add(record.user.id)

    # 3. 集めたIDの数 = その月の利用者数
    return {key: len(user_ids) for key, user_ids in count_in_month.items()}

# 器具ごとの使用時間を集計する関数
def get_product_usage():
    usage_times = {}

    for product in Product.select():
        usage_times[product.name] = 0

    for record in Record.select().join(Product):
        usage_times[record.product.name] += record.minutes

    return dict(sorted(usage_times.items(), key=lambda x: x[1], reverse=True))


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)



