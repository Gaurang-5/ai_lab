"""Simple reflex vacuum actions for the notebook's two-room example."""
def run(rooms, location="A"):
    rooms = dict(rooms)
    if set(rooms) != {"A", "B"} or location not in rooms:
        raise ValueError("Use rooms A and B and a valid start location.")
    inspected, actions = set(), []
    while len(inspected) < len(rooms):
        inspected.add(location)
        print(f"Location {location} is {'dirty' if rooms[location] else 'clean'}")
        if rooms[location]:
            rooms[location] = False
            actions.append("Suck")
            print(f"Suck -> Location {location} is now clean")
        if len(inspected) < len(rooms):
            destination = "B" if location == "A" else "A"
            direction = "Right" if destination == "B" else "Left"
            actions.append("Move " + direction)
            print(f"Move {direction} -> Move to Location {destination}")
            location = destination
    return rooms, actions

if __name__ == "__main__":
    print("Gaurang Bhatia | 1WA24CS117")
    final, actions = run({"A": True, "B": False})
    print("Total path cost:", len(actions))
