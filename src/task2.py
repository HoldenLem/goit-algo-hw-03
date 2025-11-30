import turtle


def drow_koch_line(t, length, level: int):
    """
        Draw a single Koch curve segment using recursion.
    """
    if level == 0:
        t.fd(length)
        return

    length /= 3

    drow_koch_line(t, length, level - 1)
    t.left(60)

    drow_koch_line(t, length, level - 1)
    t.right(120)

    drow_koch_line(t, length, level - 1)
    t.left(60)

    drow_koch_line(t, length, level - 1)


def draw_koch_snowflake(t: turtle.Turtle, length: float, level: int) -> None:
    """
    Draw a full Koch snowflake consisting of three Koch curve sides.
    """
    for _ in range(3):
        drow_koch_line(t, length, level)
        t.right(120)


def main() -> None:
    """Initialize turtle graphics and draw a Koch snowflake."""
    t = turtle.Turtle()
    t.speed(0)
    draw_koch_snowflake(t, length=200, level=3)
    turtle.done()


if __name__ == "__main__":
    main()
