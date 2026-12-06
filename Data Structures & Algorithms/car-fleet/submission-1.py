class Solution:

    class Custom:
        def __init__(self, position, speed, target):
            self.position = position
            self.speed = speed
            self.time = (target - position) / speed

    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        cars = []
        for i in range(len(position)):
            cars.append(self.Custom(position[i], speed[i], target))
        
        cars.sort(key = lambda car: car.position, reverse = True)

        fleets = 0
        fleetTime = 0

        for car in cars:
            if car.time > fleetTime:
                fleets += 1
                fleetTime = car.time
        return fleets