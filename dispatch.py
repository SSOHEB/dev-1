from packmeasure import carton_count


def plan_order(units: int, capacity: int) -> dict:
    cartons = carton_count(units, capacity)
    return {"ordered_units": units, "cartons": cartons}

if __name__ == "__main__":
    import argparse
    import json

    parser = argparse.ArgumentParser(description="Order dispatch")
    parser.add_argument("units", type=int)
    parser.add_argument("--capacity", type=int, default=12)
    args = parser.parse_args()
    print(json.dumps(plan_order(args.units, args.capacity)))
