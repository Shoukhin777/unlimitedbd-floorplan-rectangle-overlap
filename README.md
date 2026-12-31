# Floorplan Rectangle Overlap

Find rooms that overlap in a floor plan, and how large each overlap is.

**Created and owned by Shoukhin.** Python 3.10 or later, standard library only. Works offline.

Two rooms drawn on top of each other are easy to miss until someone builds the wall. List the rooms, and this tells you which ones overlap and by how much.

    python tool.py example.json

The example has a bathroom that runs 20 cm into the bedroom:

```json
{
  "passed": false,
  "overlaps": [
    {
      "rooms": ["bathroom", "bedroom"],
      "width": 0.2,
      "depth": 2.4,
      "area": 0.48
    }
  ]
}
```

## The file

Each room is `[x, y, width, depth]`. `x` and `y` are the corner nearest to zero. Use one unit for everything, such as metres.

```json
{
  "rooms": {
    "bedroom": [0, 0, 3.6, 4.2],
    "bathroom": [3.4, 0, 1.8, 2.4],
    "hall": [3.6, 2.4, 1.6, 1.8]
  }
}
```

Rooms that only share a wall line do not count as overlapping. The sums are exact, so 0.1 + 0.2 is 0.3 and rounding never invents an overlap.

## Limits

Rectangles only, square to the page, on one floor. Give the inside sizes if you want wall thickness left out. This is a drawing check, not a check against a building code.

## Tests

    python -m unittest -v

The tests run on Linux and Windows with Python 3.10 and 3.13.

## License

MIT

#architecture #bim #python #opensource #unlimitedbdlabs #automation
