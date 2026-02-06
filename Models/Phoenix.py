from Models.Pet import Pet

class Phoenix(Pet):
    @staticmethod
    def validate(cert):
        # กฎ: ใบรับรองไฟไม่ลามต้องเป็นจริง
        return cert is True