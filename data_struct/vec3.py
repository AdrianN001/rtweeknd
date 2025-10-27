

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



