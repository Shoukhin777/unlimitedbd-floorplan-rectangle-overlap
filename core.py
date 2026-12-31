from decimal import Decimal


def number(value, name, positive=False, signed=False):
    """Read a JSON number exactly as written, so 0.1 + 0.2 is 0.3."""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise ValueError(f"{name} must be a number")
    value = Decimal(str(value))
    if not value.is_finite() or abs(value) > 10**12:
        raise ValueError(f"{name} is out of range")
    if positive and value <= 0:
        raise ValueError(f"{name} must be more than 0")
    if value < 0 and not signed:
        raise ValueError(f"{name} must not be negative")
    return value


def plain(value, digits=6):
    value = round(value, digits)
    return int(value) if value == int(value) else float(value)


def fields(data, required, optional=()):
    if not isinstance(data, dict):
        raise ValueError("the file must hold a JSON object")
    missing, extra = set(required) - set(data), set(data) - set(required) - set(optional)
    if missing:
        raise ValueError("missing: " + ", ".join(sorted(missing)))
    if extra:
        raise ValueError("unknown: " + ", ".join(sorted(map(str, extra))))


def evaluate(data):
    """Rooms are [x, y, width, depth]. Rooms that only share a wall do not overlap."""
    fields(data, ["rooms"])
    if not isinstance(data["rooms"], dict) or len(data["rooms"]) > 2000:
        raise ValueError("rooms must be an object with at most 2000 rooms")
    rooms = {}
    for name, box in data["rooms"].items():
        if not isinstance(box, list) or len(box) != 4:
            raise ValueError(f"room {name!r} needs [x, y, width, depth]")
        x, y = (number(v, f"position of {name!r}", signed=True) for v in box[:2])
        w, d = (number(v, f"size of {name!r}", positive=True) for v in box[2:])
        rooms[name] = (x, y, x + w, y + d)
    order, found = sorted(rooms, key=lambda n: (rooms[n][0], n)), []
    for i, a in enumerate(order):
        for b in order[i + 1:]:
            if rooms[b][0] >= rooms[a][2]:
                break
            w = min(rooms[a][2], rooms[b][2]) - max(rooms[a][0], rooms[b][0])
            d = min(rooms[a][3], rooms[b][3]) - max(rooms[a][1], rooms[b][1])
            if w > 0 and d > 0:
                found.append({"rooms": sorted([a, b]), "width": plain(w), "depth": plain(d), "area": plain(w * d)})
    return {"passed": not found, "overlaps": sorted(found, key=lambda f: f["rooms"])}
