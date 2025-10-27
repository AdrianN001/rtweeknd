from data_struct import Vector3, Point3, Color
from data_struct.vec3 import unit_vector


class Ray:
    origin: Vector3 
    direction: Vector3


    def __init__(self, origin: Vector3, direction: Vector3): 
        self.origin = origin
        self.direction = direction


    def at(self, t: float) -> Vector3:
        return self.origin + t* self.direction




def hit_sphere(center: Point3, radius: float, ray: Ray) -> float:
    oc = ray.origin - center
    a = ray.direction.length_squared()
    half_b = oc.x * ray.direction.x + oc.y * ray.direction.y + oc.z * ray.direction.z
    c = oc.length_squared() - radius * radius
    
    discriminant = half_b * half_b - a*c
    if discriminant < 0:
        return -1
    return (-half_b - discriminant ** 0.5) /a

def ray_color(ray: Ray) -> Color:
    t = hit_sphere(Point3(0,0,-1), 0.5, ray)
    if t > 0.0:
        return Color(1, 0, 0)

    unit_direction = unit_vector(ray.direction)

    a = 0.5* (unit_direction.y + 1.0)
    return (1.0-a) * Color(1.0, 1.0, 1.0) + a*Color(0.3, 0.2, 1.0)
