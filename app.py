# app.py
from flask import Flask, render_template
from Models.Database import db
from Controllers.PetController import pet_controller
import os

app = Flask(__name__, template_folder='Views/templates')
app.config['SECRET_KEY'] = 'magic_school_secret'

# ตั้งค่าฐานข้อมูล SQLite
basedir = os.path.abspath(os.path.dirname(__file__))
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///' + os.path.join(basedir, 'magic_pets.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
app.register_blueprint(pet_controller)

# --- แก้ไขส่วนนี้ ---

@app.route('/')
def index():
    # หน้าแรกจะแสดงปุ่มเมนูหลัก (ลบ @app.app_context() ออกไป)
    return render_template('layout.html')

# ส่วนการสร้าง Database ให้ใช้ 'with' ครอบไว้แบบนี้ (ไม่ต้องใช้ @)
with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(debug=True)