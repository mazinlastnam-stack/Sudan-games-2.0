from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

# 1. جدول المستخدمين (الزبائن والمشرفين)
class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(50), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)
    role = db.Column(db.String(10), default='user')  # 'user' أو 'admin'
    
    # علاقة مع الطلبات: لتمكين جلب طلبات المستخدم بسهولة
    orders = db.relationship('Order', backref='customer', lazy=True)

# 2. جدول المنتجات (الألعاب والبطاقات)
class Product(db.Model):
    __tablename__ = 'products'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text)
    price = db.Column(db.Float, nullable=False)
    category = db.Column(db.String(50)) # مثال: PUBG, Free Fire, PlayStation
    image_file = db.Column(db.String(20), default='default.jpg')
    stock_status = db.Column(db.Boolean, default=True) # متوفر أم لا

# 3. جدول الطلبات (إدارة المبيعات)
class Order(db.Model):
    __tablename__ = 'orders'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    product_id = db.Column(db.Integer, db.ForeignKey('products.id'), nullable=False)
    amount = db.Column(db.Integer, default=1)
    total_price = db.Column(db.Float, nullable=False)
    
    # حالات الطلب: Pending (قيد الانتظار), Completed (مكتمل), Cancelled (ملغي)
    status = db.Column(db.String(20), default='Pending')
    
    # لتخزين اسم ملف إيصال الدفع (بنوكك أو فوري)
    payment_screenshot = db.Column(db.String(100), nullable=True)
    
    date_created = db.Column(db.DateTime, default=datetime.utcnow)

# 4. جدول التقييمات
class Review(db.Model):
    __tablename__ = 'reviews'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'))
    product_id = db.Column(db.Integer, db.ForeignKey('products.id'))
    rating = db.Column(db.Integer, nullable=False) # من 1 إلى 5
    comment = db.Column(db.String(500))
class Order(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    player_id = db.Column(db.String(50), nullable=False)
    phone = db.Column(db.String(20), nullable=False)
    game = db.Column(db.String(50), nullable=False)
    pack = db.Column(db.String(100), nullable=False)
    price = db.Column(db.Float, nullable=False)
    status = db.Column(db.String(20), default='قيد الانتظار') # الحالة الافتراضية
    date_created = db.Column(db.DateTime, default=db.func.current_timestamp())

# لا تنسَ تنفيذ db.create_all() داخل سياق التطبيق لإنشاء الجدول الجديد
