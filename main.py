import random
import time

class Truck:
    def __init__(self,brand,fuel=100):
        self.brand=brand
        self.fuel=fuel

    def drive(self,distance):
        fuel_needed=distance*0.5

        if self.fuel>=fuel_needed:
            self.fuel-=fuel_needed
            print(f"You delivered the load! {distance} km distance covered.")
            print(f"Fuel consumed: {fuel_needed}% | Remaining Fuel: {self.fuel}%")
            return True
        else:
            print(f"Not enough fuel! Go refuel first!")
            return False

    def refuel(self):
        self.fuel=100
        print("Car refueled to 100%!")

class Cargo:
    def __init__(self):
        self.distance=random.randint(1, 200)
        self.weight=random.randint(1, 10)
        self.fare=self.distance*self.weight*random.randint(3, 8)

    def info(self):
        print(f"New load offer. Distance: {self.distance} km | Weight: {self.weight} ton | Fare: ${self.fare}")

class Human:
    def __init__(self,name,truck):
        self.name=name
        self.truck=truck
        self.money=0

    def take_cargo(self):
        cargo=Cargo()
        cargo.info()
        accept=input("Accept this cargo? (yes/no)").lower()
        if accept=="yes":
            success=self.truck.drive(cargo.distance,cargo.weight)
            if success:
                self.money+=cargo.fare
                print(f"You earned ${cargo.fare}. Total: ${self.money}")
            else:
                print("Not enough fuel! Go refuel first!")
        else:
            print("Cargo ignored.")

    def play(self):
        print(f"\nWelcome {self.name}! You are a truck driver with a {self.truck.brand}.")
        print("Try to earn as much money as possible!\n")
        time.sleep(1)

        while True:
            action=input("\nChoose action (drive/refuel/status/exit): ").lower()
            if action=="drive":
                self.take_cargo()
            elif action=="refuel":
                self.truck.refuel()
            elif action=="status":
                print(f"Car fuel: {self.truck.fuel}% | Money: ${self.money}")
            elif action=="exit":
                print(f"\nGame over! You earned a total of ${self.money}.")
                break
            else:
                print("Invalid action!")

my_truck=Truck("Mercedes-Benz Actros L")
driver=Human("Mirhuseyn",my_truck)
driver.play()