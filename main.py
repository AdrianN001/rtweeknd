import logging
import color
from data_struct import Vector3, Point3
from ray import *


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

    aspect_ratio = 16.0 / 9.0
    image_width = 400
    
    # Image height mindestens 1 
    image_height = int(image_width / aspect_ratio)
    image_height = 1 if image_height < 1 else image_height

    # Camera
    focal_length = 1 
    viewport_height = 2.0 
    viewport_width = viewport_height * (float(image_width) / image_height)
    camera_center = Point3(0.0,0.0,0.0)

    # Calculate the vectors across the horizontal and down the vertical viewport edges
    viewport_u = Vector3(viewport_width, 0.0, 0.0)
    viewport_v = Vector3(0, -viewport_height, 0)

    # Calculate the horizontal and vertical delta vectors from pixel to pixel
    pixel_delta_u = viewport_u / image_width
    pixel_delta_v = viewport_v / image_height

    # Calculate the location of the upper left pixel 
    viewport_upper_left = camera_center - Vector3(0, 0, focal_length) - viewport_u/2 - viewport_v/2 
    pixel00_loc = viewport_upper_left + 0.5 * (pixel_delta_u + pixel_delta_v)
    
    buffer.append(f"P3")
    buffer.append(f"{image_width} {image_height}")
    buffer.append(f"255")

    for j in range(image_height):
        #logger.info(f"Scanlines remaining: {image_height - j}")
        for i in range(image_width):
            
            pixel_center = pixel00_loc + (i*pixel_delta_u) + (j * pixel_delta_v)
            ray_direction = pixel_center - camera_center
            r = Ray(camera_center, ray_direction)

            pixel_color = ray_color(r)

            color.write_color(buffer, pixel_color) 


    write_to_file("output.ppm", buffer)

if __name__ == "__main__":
    main([])
