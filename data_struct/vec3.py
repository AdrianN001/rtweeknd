

from logging import raiseExceptions


class Vector3:
    values: list[float]


    def __init__(self, *args: float) -> None:
        self.values = [0.0, 0.0, 0.0] 
        if len(args) >= 3:
            for i in range(3):
                self.values[i] = args[i]


    @property
    def x(self) -> float:
        return self.values[0]
    
    @property
    def y(self) -> float:
        return self.values[1]

    @property
    def z(self) -> float:
        return self.values[2]

    # Length 

    def length(self) -> float:
        return (self.length_squared()) ** 0.5

    def length_squared(self) -> float:
        return self.x ** 2 + self.y ** 2 + self.z ** 2

    # Operations

    def __mul__(self, other): 
        if isinstance(other, float) or isinstance(other, int):
            x = self.x * other
            y = self.y * other
            z = self.z * other

            return Vector3(x, y, z)
        raise NotImplementedError("Not implemented.")

    def __rmul__(self,other):
        return self*other

    def __truediv__(self, other): 
        if isinstance(other, float) or isinstance(other, int):
            if other != 0:
                return self * (1/other)
            raise ZeroDivisionError()
        raise NotImplementedError("Not implemented.")

    def __sub__(self, other): 
        if isinstance(other, Vector3):
            x = self.x - other.x
            y = self.y - other.y
            z = self.z - other.z
            
            return Vector3(x,y,z)
        raise NotImplementedError("Not implemented.")

    def __add__(self, other): 
        if isinstance(other, Vector3):
            x = self.x + other.x
            y = self.y + other.y
            z = self.z + other.z
            
            return Vector3(x,y,z)
        raise NotImplementedError("Not implemented.")


def unit_vector(v: Vector3) -> Vector3:
    return v / v.length()


# alias
Color =     Vector3
Point3 =    Vector3
