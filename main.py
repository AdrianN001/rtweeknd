import logging
import color
from data_struct import Vector3

IMAGE_WIDTH = 1280
IMAGE_HEIGHT = 720

def write_to_file(file_name: str, buffer: list[str]) -> None:
    with open(file_name, "w") as file: 
        for line in buffer:
            file.write(line)
            file.write("\n")

def init_logger() -> logging.Logger:
    logging.basicConfig(level=logging.DEBUG, handlers=[
        logging.StreamHandler()
        ])
    logger = logging.getLogger(__name__)
    return logger


def main(args: list[str]) -> None:
    buffer = list()

    logger = init_logger()

    buffer.append(f"P3")
    buffer.append(f"{IMAGE_WIDTH} {IMAGE_HEIGHT}")
    buffer.append(f"255")

    for j in range(IMAGE_HEIGHT):
        logger.info(f"Scanlines remaining: {IMAGE_HEIGHT - j}")
        for i in range(IMAGE_WIDTH):
            r_value = i / IMAGE_WIDTH
            g_value = j / IMAGE_HEIGHT
            b_value = (i+j) / 2
            pixel = Vector3(r_value, g_value, b_value)

            color.write_color(buffer, pixel) 


    write_to_file("output.ppm", buffer)

if __name__ == "__main__":
    main([])
