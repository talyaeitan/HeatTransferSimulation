class Body:
    def __init__(self, mass: float, specific_heat: float, temperature: float):
        if mass <= 0:
            raise ValueError("Mass must be greater than 0.")
        if specific_heat <= 0:
            raise ValueError("Specific heat capacity must be greater than 0.")
        if temperature < 0:
            raise ValueError("Temperature must be 0 or greater.")

        self.mass = mass
        self.specific_heat = specific_heat
        self.temperature = temperature

    def add_heat(self, heat: float) -> float:
        delta_t = heat / (self.mass * self.specific_heat)
        self.temperature += delta_t
        return self.temperature


if __name__ == "__main__":
    body = Body(100, 0.15, 200)
    print(body.add_heat(20))
    print(body.add_heat(-40))