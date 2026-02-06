from Models.Pet import Pet

class Owl(Pet):
    @staticmethod
    def validate(distance):
        # กฎ: ระยะทางห้ามต่ำกว่า 100 km
        return float(distance) >= 100