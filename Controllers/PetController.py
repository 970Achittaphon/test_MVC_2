from flask import Blueprint, render_template, request, redirect, url_for, flash
from Models.PetTable import PetTable

pet_controller = Blueprint('pet_controller', __name__)

# --- Route สำหรับแสดงหน้า View (แยกตามประเภท) ---

@pet_controller.route('/register/phoenix')
def phoenix_page():
    return render_template('phoenix.html', pet_type="Phoenix")

@pet_controller.route('/register/dragon')
def dragon_page():
    return render_template('dragon.html', pet_type="Dragon")

@pet_controller.route('/register/owl')
def owl_page():
    return render_template('owl.html', pet_type="Owl")

# --- Route สำหรับรับค่าจาก Form (แยกตามประเภท) ---

@pet_controller.route('/add_phoenix', methods=['POST'])
def add_phoenix():
    # รับค่าจาก phoenix.html (ส่งมาเป็น Radio button 'True'/'False')
    cert = request.form.get('cert') == 'True'
    
    success, msg = PetTable.add_pet(
        "Phoenix", 
        request.form.get('health_date'), 
        request.form.get('vaccines'), 
        cert
    )
    flash(msg, "success" if success else "danger")
    return redirect(url_for('pet_controller.phoenix_page'))

@pet_controller.route('/add_dragon', methods=['POST'])
def add_dragon():
    # รับค่าจาก dragon.html (ส่งมาเป็นตัวเลขมลพิษ)
    pollution = request.form.get('pollution')
    
    success, msg = PetTable.add_pet(
        "Dragon", 
        request.form.get('health_date'), 
        request.form.get('vaccines'), 
        pollution
    )
    flash(msg, "success" if success else "danger")
    return redirect(url_for('pet_controller.dragon_page'))

@pet_controller.route('/add_owl', methods=['POST'])
def add_owl():
    # รับค่าจาก owl.html (ส่งมาเป็นตัวเลขระยะทาง)
    distance = request.form.get('distance')
    
    success, msg = PetTable.add_pet(
        "Owl", 
        request.form.get('health_date'), 
        request.form.get('vaccines'), 
        distance
    )
    flash(msg, "success" if success else "danger")
    return redirect(url_for('pet_controller.owl_page'))

# --- Route สำหรับรายงาน ---

@pet_controller.route('/report')
def report_page():
    report_data = PetTable.get_report()
    return render_template('report.html', report_data=report_data)