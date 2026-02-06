from Models.Pet import Pet

class Dragon(Pet):
    @staticmethod
    def validate(pollution):
        # กฎ: มลพิษห้ามเกิน 70%
        return float(pollution) <= 70