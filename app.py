from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'sudan_games_secure_key_2026' # مفتاح تشفير الجلسات
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# كلمة المرور الخاصة بك (يمكنك تغييرها من هنا)
ADMIN_PASSWORD = "admin123" 

db = SQLAlchemy(app)

class Order(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    player_id = db.Column(db.String(50), nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    game = db.Column(db.String(50), nullable=False)
    pack = db.Column(db.String(100), nullable=False)
    price = db.Column(db.Float, nullable=False)
    status = db.Column(db.String(20), default='قيد الانتظار')
    date_created = db.Column(db.DateTime, default=datetime.utcnow)

with app.app_context():
    db.create_all()

@app.route('/')
def index():
    return render_template('index.html')

# صفحة تسجيل الدخول
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        password = request.form.get('password')
        if password == ADMIN_PASSWORD:
            session['logged_in'] = True
            return redirect(url_for('admin'))
        else:
            return render_template('login.html', error="كلمة المرور غير صحيحة!")
    return render_template('login.html')

# تسجيل الخروج
@app.route('/logout')
def logout():
    session.pop('logged_in', None)
    return redirect(url_for('login'))

# تحديث مسار الإدارة للتحقق من تسجيل الدخول
@app.route('/admin')
def admin():
    if not session.get('logged_in'):
        return redirect(url_for('login'))
    
    orders = Order.query.order_by(Order.date_created.desc()).all()
    return render_template('admin.html', orders=orders)

@app.route('/api/submit_order', methods=['POST'])
def submit_order():
    try:
        data = request.json
        new_order = Order(
            player_id=str(data['player_id']),
            phone=str(data['phone']),
            game=data['game'],
            pack=data['pack'],
            price=float(data['price'])
        )
        db.session.add(new_order)
        db.session.commit()
        return jsonify({"status": "success", "order_id": new_order.id}), 201
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)}), 400

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
