from fastapi import FastAPI, HTTPException, UploadFile, File
import csv

from classes.soldier import Soldier
from classes.dorm import Dorm


app = FastAPI()


@app.post("/assignWithCsv")
async def assign(file: UploadFile = File(...)):

    dorm_a = Dorm()
    dorm_b = Dorm()

    waiting_list = []
    each_soldier_info = []

    with open(file.filename, mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        next(reader)
        for row in reader:

                create_soldier = Soldier(row["מספר אישי"], row["שם פרטי"], row["שם משפחה"], row["מין"], row["עיר מגורים"], row["מרחק מהבסיס"])

                if len(dorm_a.list_of_taken_beds) < dorm_a.max_capacity:
                    dorm_a.list_of_taken_beds.append(create_soldier)
                    create_soldier.status = "Assigned"
                    location_bed = len(dorm_a.list_of_taken_beds)
                    create_soldier.bed_location = location_bed
                elif len(dorm_b.list_of_taken_beds) < dorm_b.max_capacity:
                    dorm_b.list_of_taken_beds.append(create_soldier)
                    create_soldier.status = "Assigned"
                    location_bed = len(dorm_b.list_of_taken_beds)
                    create_soldier.bed_location = location_bed
                else:
                    for index, item in enumerate(dorm_a.list_of_taken_beds):
                        if create_soldier.far_from_base > item.far_from_base:
                            item.status = "waiting"
                            item.bed_location = None
                            waiting_list.append(item)
                            dorm_a.list_of_taken_beds[index] = create_soldier
                            create_soldier.status = "Assigned"
                            location_bed = index
                            create_soldier.bed_location = location_bed
                            break

                    if create_soldier.status == "waiting":
                        for index, item in enumerate(dorm_b.list_of_taken_beds):
                            if create_soldier.far_from_base > item.far_from_base:
                                item.status = "waiting"
                                item.bed_location = None
                                waiting_list.append(item)
                                dorm_b.list_of_taken_beds[index] = create_soldier
                                create_soldier.status = "Assigned"
                                location_bed = index
                                create_soldier.bed_location = location_bed
                                break

                    elif create_soldier.status != "Assigned":
                        waiting_list.append(create_soldier)

                each_soldier_info.append(create_soldier)

    soldier_info = []
    for i in each_soldier_info:
        if i.status == "Assigned":
            soldier_info.append(f"{i.first_name} {i.last_name} is Assigned. location: {i.bed_location}")
        else:
            soldier_info.append(f"{i.first_name} {i.last_name} not assigned yet. he in the waiting list")


    return {"assign_soldiers" : (len(dorm_a.list_of_taken_beds) + len(dorm_b.list_of_taken_beds)),
            "soldier_in_waiting_list" : len(waiting_list),
            "soldier_info" : soldier_info}




@app.get("/space")
def get_info_about_rooms(file: UploadFile = File(...)):
    dorm_a = Dorm()
    dorm_b = Dorm()

    waiting_list = []
    each_soldier_info = []

    with open(file.filename, mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        next(reader)
        for row in reader:

                create_soldier = Soldier(row["מספר אישי"], row["שם פרטי"], row["שם משפחה"], row["מין"], row["עיר מגורים"], row["מרחק מהבסיס"])

                if len(dorm_a.list_of_taken_beds) < dorm_a.max_capacity:
                    dorm_a.list_of_taken_beds.append(create_soldier)
                    create_soldier.status = "Assigned"
                    location_bed = len(dorm_a.list_of_taken_beds)
                    create_soldier.bed_location = location_bed
                elif len(dorm_b.list_of_taken_beds) < dorm_b.max_capacity:
                    dorm_b.list_of_taken_beds.append(create_soldier)
                    create_soldier.status = "Assigned"
                    location_bed = len(dorm_b.list_of_taken_beds)
                    create_soldier.bed_location = location_bed
                else:
                    for index, item in enumerate(dorm_a.list_of_taken_beds):
                        if create_soldier.far_from_base > item.far_from_base:
                            item.status = "waiting"
                            item.bed_location = None
                            waiting_list.append(item)
                            dorm_a.list_of_taken_beds[index] = create_soldier
                            create_soldier.status = "Assigned"
                            location_bed = index
                            create_soldier.bed_location = location_bed
                            break

                    if create_soldier.status == "waiting":
                        for index, item in enumerate(dorm_b.list_of_taken_beds):
                            if create_soldier.far_from_base > item.far_from_base:
                                item.status = "waiting"
                                item.bed_location = None
                                waiting_list.append(item)
                                dorm_b.list_of_taken_beds[index] = create_soldier
                                create_soldier.status = "Assigned"
                                location_bed = index
                                create_soldier.bed_location = location_bed
                                break

                    elif create_soldier.status != "Assigned":
                        waiting_list.append(create_soldier)

                each_soldier_info.append(create_soldier)

    number_of_soldier_with_room = 0
    for i in each_soldier_info:
        if i.status == "Assigned":
            number_of_soldier_with_room += 1
    number_of_full_rooms = number_of_soldier_with_room // 8

    number_of_sum_empty_beds = number_of_soldier_with_room % 8
    if number_of_sum_empty_beds != 0:
            number_of_sum_empty_beds = 1

    number_of_empty_rooms = 0
    if number_of_full_rooms != 20:
        number_of_empty_rooms = 20 - number_of_full_rooms

    return {"number_of_full_rooms" : number_of_full_rooms,
            "number_of_sum_empty_beds" : number_of_sum_empty_beds,
            "number_of_empty_rooms" : number_of_empty_rooms}


@app.get("/waitingList")
def get_waiting_list(file: UploadFile = File(...)):

        dorm_a = Dorm()
        dorm_b = Dorm()

        waiting_list = []
        each_soldier_info = []

        with open(file.filename, mode="r", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            next(reader)
            for row in reader:

                create_soldier = Soldier(row["מספר אישי"], row["שם פרטי"], row["שם משפחה"], row["מין"],
                                         row["עיר מגורים"], row["מרחק מהבסיס"])

                if len(dorm_a.list_of_taken_beds) < dorm_a.max_capacity:
                    dorm_a.list_of_taken_beds.append(create_soldier)
                    create_soldier.status = "Assigned"
                    location_bed = len(dorm_a.list_of_taken_beds)
                    create_soldier.bed_location = location_bed
                elif len(dorm_b.list_of_taken_beds) < dorm_b.max_capacity:
                    dorm_b.list_of_taken_beds.append(create_soldier)
                    create_soldier.status = "Assigned"
                    location_bed = len(dorm_b.list_of_taken_beds)
                    create_soldier.bed_location = location_bed
                else:
                    for index, item in enumerate(dorm_a.list_of_taken_beds):
                        if create_soldier.far_from_base > item.far_from_base:
                            item.status = "waiting"
                            item.bed_location = None
                            waiting_list.append(item)
                            dorm_a.list_of_taken_beds[index] = create_soldier
                            create_soldier.status = "Assigned"
                            location_bed = index
                            create_soldier.bed_location = location_bed
                            break

                    if create_soldier.status == "waiting":
                        for index, item in enumerate(dorm_b.list_of_taken_beds):
                            if create_soldier.far_from_base > item.far_from_base:
                                item.status = "waiting"
                                item.bed_location = None
                                waiting_list.append(item)
                                dorm_b.list_of_taken_beds[index] = create_soldier
                                create_soldier.status = "Assigned"
                                location_bed = index
                                create_soldier.bed_location = location_bed
                                break

                    elif create_soldier.status != "Assigned":
                        waiting_list.append(create_soldier)

                each_soldier_info.append(create_soldier)

        return {"waiting_list" : len(waiting_list)}



@app.get("/search/{search_keyword}")
def search_soldier_by_number(file: UploadFile = File(...)):
    dorm_a = Dorm()
    dorm_b = Dorm()

    waiting_list = []
    each_soldier_info = []

    with open(file.filename, mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        next(reader)
        for row in reader:

            create_soldier = Soldier(row["מספר אישי"], row["שם פרטי"], row["שם משפחה"], row["מין"],
                                     row["עיר מגורים"], row["מרחק מהבסיס"])

            if len(dorm_a.list_of_taken_beds) < dorm_a.max_capacity:
                dorm_a.list_of_taken_beds.append(create_soldier)
                create_soldier.status = "Assigned"
                location_bed = len(dorm_a.list_of_taken_beds)
                create_soldier.bed_location = location_bed
            elif len(dorm_b.list_of_taken_beds) < dorm_b.max_capacity:
                dorm_b.list_of_taken_beds.append(create_soldier)
                create_soldier.status = "Assigned"
                location_bed = len(dorm_b.list_of_taken_beds)
                create_soldier.bed_location = location_bed
            else:
                for index, item in enumerate(dorm_a.list_of_taken_beds):
                    if create_soldier.far_from_base > item.far_from_base:
                        item.status = "waiting"
                        item.bed_location = None
                        waiting_list.append(item)
                        dorm_a.list_of_taken_beds[index] = create_soldier
                        create_soldier.status = "Assigned"
                        location_bed = index
                        create_soldier.bed_location = location_bed
                        break

                if create_soldier.status == "waiting":
                    for index, item in enumerate(dorm_b.list_of_taken_beds):
                        if create_soldier.far_from_base > item.far_from_base:
                            item.status = "waiting"
                            item.bed_location = None
                            waiting_list.append(item)
                            dorm_b.list_of_taken_beds[index] = create_soldier
                            create_soldier.status = "Assigned"
                            location_bed = index
                            create_soldier.bed_location = location_bed
                            break

                elif create_soldier.status != "Assigned":
                    waiting_list.append(create_soldier)

            each_soldier_info.append(create_soldier)

    for i in each_soldier_info:
        if i == search_keyword:
            if i.status == "Assigned":
                his_location = i.bed_location
            else:
                his_location = "in the waiting list"
            return {"is_assign" : i.status,
                    "has_bad" : his_location}
    return {"is_found" : "the soldier not in the system"}