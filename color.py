from data_struct import Vector3 as Color

def write_color(buffer: list[str], color: Color) -> None:
    r_val, g_val, b_val = color.x, color.y, color.y

    r, g, b = int(r_val * 255.99), int(g_val * 255.99), int(b_val * 255.99)

    buffer.append(f"{r} {g} {b}")
