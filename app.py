from flask import Flask, render_template
from models import initialize_database, Product, Record
from routes import blueprints

app = Flask(__name__)

# データベースの初期化
initialize_database()

# 各Blueprintをアプリケーションに登録
for blueprint in blueprints:
    app.register_blueprint(blueprint)

# 器具ごとの使用時間を集計する関数
def get_product_usage():
    usage_times = {}

    for product in Product.select():
        usage_times[product.name] = 0

    for record in Record.select().join(Product):
        usage_times[record.product.name] += record.minutes

    return dict(sorted(usage_times.items(), key=lambda x: x[1], reverse=True))

# ホームページのルート
@app.route('/')
def index():
    usage_times = get_product_usage()
    return render_template('index.html', usage_times=usage_times)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)
