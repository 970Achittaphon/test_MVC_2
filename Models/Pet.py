from Models.Database import db

class Pet(db.Model):
    __tablename__ = 'pets'
    pet_id = db.Column(db.Integer, primary_key=True)
    pet_type = db.Column(db.String(50), nullable=False)
    health_check_date = db.Column(db.String(20), nullable=False)
    vaccine_count = db.Column(db.Integer, nullable=False)
    special_info = db.Column(db.String(100), nullable=False)
    status = db.Column(db.String(20), nullable=False)