class Plant:
    def __init__(self, name: str, age: int) -> None:
        self.name = name
        self.age = age


def water_plant(plant_name: str) -> None:
    if plant_name == plant_name.capitalize():
        print(f"Watering {plant_name}: [OK]")
    else:
        raise PlantError(f"Invalid plant name to water: '{plant_name}'")


class GardenError(Exception):
    def __init__(self, message: str = "Unknown garden error") -> None:
        super().__init__(message)


class PlantError(GardenError):
    def __init__(self, message: str = "Unknown plant error") -> None:
        super().__init__(message)


def test_watering_system() -> None:
    valid_plants = [
        Plant("Tomato", 1),
        Plant("Lettuce", 2),
        Plant("Carrots", 1),
    ]

    try:
        print("Testing valid plants...")
        print("Opening watering system")
        for p in valid_plants:
            water_plant(p.name)
    except PlantError as ex:
        print(f"Caught {ex.__class__.__name__}: {ex}")
    finally:
        print("Closing watering system\n")

    invalid_plants = [
        Plant("Tomato", 1),
        Plant("lettuce", 2),
        Plant("Carrots", 1),
    ]
    try:
        print("Testing invalid plants...")
        print("Opening watering system")
        for p in invalid_plants:
            water_plant(p.name)
    except PlantError as ex:
        print(f"Caught {ex.__class__.__name__}: {ex}")
        print(".. ending tests and returning to main")
        return
    finally:
        print("Closing watering system\n")


def main() -> None:
    print("=== Garden Watering System ===\n")
    test_watering_system()
    print("Cleanup always happens, even with errors!")


if __name__ == "__main__":
    main()
