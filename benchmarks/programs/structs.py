class Point:
    def __init__(self, x, y):
        self.x, self.y = x, y

def dist2(a, b):
    dx = a.x - b.x
    dy = a.y - b.y
    return dx * dx + dy * dy

p = Point(0, 0)
v = Point(3, 4)
p.x += v.x
p.y += v.y
print(p.x)
print(p.y)
print(dist2(p, Point(0, 0)))
