class Plant:
    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age


class WaterTank:
    def __init__(self, capacity: int) -> None:
        self.capacity = capacity
        self.water_lvl = 0

    def fill_tank(self) -> None:
        self.water_lvl = self.capacity

    def to_water(self) -> None:
        if self.water_lvl < 5:
            raise WaterError("Not enough water in the tank!")
        print("Watering...")


class GardenError(Exception):
    def __init__(self, message: str = "Unknown garden error") -> None:
        super().__init__(message)


class PlantError(GardenError):
    def __init__(self, message: str = "Unknown plant error") -> None:
        super().__init__(message)


class WaterError(GardenError):
    def __init__(self, message: str = "Unknown water error") -> None:
        super().__init__(message)


def eat(plant: Plant) -> None:
    if plant.age > 5:
        raise PlantError(f"The {plant.name} plant is wilting!")


def test_custom_errors() -> None:
    print("=== Custom Garden Errors Demo ===\n")
    print("Testing PlantError...")
    p = Plant("tomato", 19)
    try:
        eat(p)
    except PlantError as ex:
        print(f"Caught {ex.__class__.__name__}: {ex}\n")
    print("Testing WaterError...")
    tank = WaterTank(10)
    try:
        tank.to_water()
    except WaterError as ex:
        print(f"Caught {ex.__class__.__name__}: {ex}\n")

    print("Testing catching all garden errors...")
    try:
        eat(p)
    except GardenError as ex:
        print(f"Caught GardenError: {ex}")
    try:
        tank.to_water()
    except GardenError as ex:
        print(f"Caught GardenError: {ex}")
    print()
    print("All custom error types work correctly!")


if __name__ == "__main__":
    test_custom_errors()
