def evaluate(data):
    if not isinstance(data,dict) or set(data) != {'rooms'}: raise ValueError("fields")
    rooms = data['rooms']
    from itertools import combinations
    if any(len(r)!=4 or r[2]<=0 or r[3]<=0 for r in rooms.values()): raise ValueError('rectangle')
    return {'overlaps':[[a,b] for a,b in combinations(sorted(rooms),2) if min(rooms[a][0]+rooms[a][2],rooms[b][0]+rooms[b][2])>max(rooms[a][0],rooms[b][0]) and min(rooms[a][1]+rooms[a][3],rooms[b][1]+rooms[b][3])>max(rooms[a][1],rooms[b][1])]}
