from datetime import datetime
import math

class Vehicle:
    def __init__(self,registration_no,vehicle_type):
        self.registration_no=registration_no
        self.vehicle_type=vehicle_type
        self.entry_time=None #set by system

class ParkingSlot:
    def __init__(self,slot_number):
        self.slot_number=slot_number
        self.occupied=False
        self.vehicle=None

class CarPark:
    def __init__(self,slots):
        self.slots=slots
        self.rates={
            "motorcycle":20,
            "car":50,
            "truck":60
        }  #costs/hour

    #find free slot
    def find_free_slot(self):

        for slot in self.slots:

            if not slot.occupied:
                return slot #IE if slot slot4 is empty the slot becomes ParkingSlot
        return None

    #park vehicle
    def park_vehicle(self):

        registration_no=input("Registration number:")
        vehicle_type=input("Vehicle type(motorcycle,car/truck):").lower()

        if vehicle_type not in self.rates:
            print("Invalid  vehicle type")
            return

        #check if already parked
        for slot in self.slots:
            if slot.occupied and slot.vehicle.registration_no==registration_no:
                print("Vehicle is already parked")
                return

        slot=self.find_free_slot()

        if slot is None:
            print("Parking is full")
            return

        vehicle=Vehicle(registration_no,vehicle_type)
        vehicle.entry_time=datetime.now()

        slot.vehicle=vehicle
        slot.occupied=True

        print(f'Vehicle parked in slot{slot.slot_number}')

    #remove vehicle
    def remove_vehicle(self):

        registration_no=input("Enter registration number")

        for slot in self.slots:

            if slot.occupied and slot.vehicle.registration_no==registration_no:
                exit_time=datetime.now() #time of entry

                parked_seconds=(exit_time-slot.vehicle.entry_time).total_seconds()

                hours=math.ceil(parked_seconds/3600)

                fee=hours*self.rates[slot.vehicle.vehicle_type]

                print("\nVehicle removed")
                print("Hours parked:",hours)
                print("Parking fee:R",fee)

                slot.vehicle=None
                slot.occupied=False

                return

            print("Vehicle not found")

    def status(self):

        occupied=0

        for slot in self.slots:
            if slot.occupied:
                 occupied+=1

        free=len(self.slots)-occupied

        print("Car Park status")
        print("Total slots:",len(self.slots))
        print("Occupied:",occupied)
        print("Free:",free)

    #list
    def list_vehicles(self):

        found = False

        print("Currently Parked Vehicles")

        for slot in self.slots:

            if slot.occupied:
                found = True
                print("Slot:", slot.slot_number)
                print("Registration:", slot.vehicle.registration_no)
                print("Type:", slot.vehicle.vehicle_type)
                print("Entry Time:", slot.vehicle.entry_time)

        if not found:
            print("No vehicles parked")

    #Menu       
    def menu(self):

        while True:

            print("MENU:")
            print("1.Park Vehicle")
            print("2.Remove Vehicle")
            print("3.View Status")
            print("4.List Vehicles")
            print("5.Exit")

            choice = input("Choose an option:")

            if choice == "1":
                self.park_vehicle()

            elif choice == "2":
                self.remove_vehicle()

            elif choice == "3":
                self.status()

            elif choice == "4":
                self.list_vehicles()

            elif choice == "5":
                print("Goodbye!")
                break

            else:
                print("Invalid choice") 

def main():
    total=int(input("Enter total parking slots"))
    slots=[]
    for i in range(total):#ONE PARKING SLOT OBJECT IS CREATED FOR EACH LOOP,
    #First loop creates ParkingSlot(1) [Slot1] added to list
        slots.append(ParkingSlot(i+1))  #add new slot to the list #start numbering from 1 
    carpark=CarPark(slots)
    carpark.menu()
main()
