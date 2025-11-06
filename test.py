from circle import Circle
from rectangle import Rectangle

def main():
    c1 = Circle(0, 0, 1)
    c2 = Circle(1, 1, 2)

    print("=== Cirklar ===")
    print(c1)
    print(c2)
    print("c1 area:", c1.area)
    print("c2 area:", c2.area)
    print("c2 > c1:", c2 > c1)
    print("c1 är enhetscirkel:", c1.is_unit_circle())
    c1.move(2, 3)
    print("Flyttad c1:", c1)

    r1 = Rectangle(0, 0, 2, 2)
    r2 = Rectangle(1, 1, 3, 2)

    print("\n=== Rektanglar ===")
    print(r1)
    print(r2)
    print("r1 area:", r1.area)
    print("r2 area:", r2.area)
    print("r2 > r1:", r2 > r1)
    print("r1 är kvadrat:", r1.is_square())
    r1.move(-1, -1)
    print("Flyttad r1:", r1)

if __name__ == "__main__":
    main()
