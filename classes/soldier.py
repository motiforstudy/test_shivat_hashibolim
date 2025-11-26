

class Soldier:

    def __init__(self, personal_number: int, first_name: str, last_name: str, gender: str, city: str, far_from_base: int, status: str = "waiting"):
        self.personal_number = personal_number
        self.first_name = first_name
        self.last_name = last_name
        self.gender = gender
        self.city = city
        self.far_from_base = far_from_base
        self.status = status
        self.bed_location = None