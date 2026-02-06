from Models.Database import db
from Models.Pet import Pet
from Models.Phoenix import Phoenix
from Models.Dragon import Dragon
from Models.Owl import Owl
import random

class PetTable:
    @staticmethod
    def generate_valid_id():
        first = random.randint(1, 9)
        rest = ''.join([str(random.randint(0, 9)) for _ in range(7)])
        return int(str(first) + rest)

    @staticmethod
    def add_pet(pet_type, health_date, vaccines, special_val):
        # เรียกใช้ Model เฉพาะตัวมาตรวจสอบ
        if pet_type == "Phoenix":
            is_accepted = Phoenix.validate(special_val)
        elif pet_type == "Dragon":
            is_accepted = Dragon.validate(special_val)
        elif pet_type == "Owl":
            is_accepted = Owl.validate(special_val)
        
        status = "ACCEPTED" if is_accepted else "REJECTED"
        new_id = PetTable.generate_valid_id()
        
        new_pet = Pet(
            pet_id=new_id,
            pet_type=pet_type,
            health_check_date=health_date,  
            vaccine_count=vaccines,        
            special_info=str(special_val),  
            status=status
        )
        
        db.session.add(new_pet)
        db.session.commit()
        return is_accepted, f"รหัสอาหาร: {new_id} | สถานะ: {status}"

    @staticmethod
    def get_report():
        return db.session.query(
            Pet.pet_type, Pet.status, db.func.count(Pet.pet_id)
        ).group_by(Pet.pet_type, Pet.status).all()