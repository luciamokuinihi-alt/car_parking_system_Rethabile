import math
from datetime import datetime
from parkingslot import ParkingSlot
from vehicle import Vehicle

def main():
    total=int(input("Enter total parking slots"))
    carpark=CarPark(total)
    carpark.menu()
main()
