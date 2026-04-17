def circle_area(radius):
    if radius <= 0:
        raise ValueError("Dimensions must be strictly positive.")
    return 3.1416 * radius * radius

def circle_perimeter(radius):
    if radius <= 0:
        raise ValueError("Dimensions must be strictly positive.")
    return 2 * 3.1416 * radius

def rectangle_area(width,heigth):
    if heigth <= 0 or width <= 0:
        raise ValueError("Dimensions must be strictly positive.")
    return width * heigth

def rectangle_perimeter(width,heigth):
    if width <= 0 or heigth <= 0:
        raise ValueError("Dimensions must be strictly positive.")
    return 2 * (width + heigth)

def triangle_area(base,height):
    if base <= 0 or height <= 0:
        raise ValueError("Dimensions must be strictly positive.")
    return 0.5 * base * height

