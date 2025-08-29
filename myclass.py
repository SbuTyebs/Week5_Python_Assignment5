# Activity 1: Design Your Own Class! 🏗️
class Smartphone:
    # A class representing a smartphone.
    def __init__(self, brand, model, storage, camera_mp):
        # Constructor to initialize a Smartphone object.
        self.brand = brand
        self.model = model
        self.storage = storage
        self.camera_mp = camera_mp
        self.is_on = False

    def power_on(self):
        # Turns the smartphone on.
        self.is_on = True
        print(f"{self.brand} {self.model} is now ON.")

    def power_off(self):
        # Turns the smartphone off.
        self.is_on = False
        print(f"{self.brand} {self.model} is now OFF.")

    def take_photo(self):
        # Simulates taking a photo.
        if self.is_on:
            print(f"Took a photo with {self.camera_mp}MP camera.")
        else:
            print("Please turn on the phone first.")

    def check_storage(self):
        # Checks available storage.
        print(f"Available storage: {self.storage} GB.")

class GamingPhone(Smartphone):
    # A class representing a gaming smartphone, inheriting from Smartphone.
    def __init__(self, brand, model, storage, camera_mp, cooling_system):
        # Constructor for GamingPhone, calls superclass constructor and adds cooling system.
        super().__init__(brand, model, storage, camera_mp)
        self.cooling_system = cooling_system

    def activate_cooling(self):
        # Activates the cooling system.
        print(f"Activating {self.cooling_system} cooling system for optimal gaming.")

# Example
my_phone = Smartphone("Samsung", "Galaxy S21", 128, 12)
my_phone.power_on()
my_phone.take_photo()
my_phone.check_storage()
my_phone.power_off()

gaming_phone = GamingPhone("ROG", "Phone 5", 256, 64, "LiquidCool 2.0")
gaming_phone.power_on()
gaming_phone.activate_cooling()
gaming_phone.take_photo()
gaming_phone.power_off()
