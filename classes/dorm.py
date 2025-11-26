from classes.soldier import Soldier


class Dorm:

    def __init__(self):
        self.rooms = [1,2,3,4,5,6,7,8,9,10]
        self.beds = [1,2,3,4,5,6,7,8]
        self.list_of_taken_beds = []
        self.max_capacity = 80