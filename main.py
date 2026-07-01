from abc import ABC, abstractmethod
class BaseVehicle(ABC):
    def __init__(self):
        self.__odometer = 0
    @property
    def odometer(self):
        return self.__odometer
    @abstractmethod
    def calculate_efficiency(self):
        pass
    def drive(self, distance):
        if distance<=0:
            raise ValueError("Khoang cach ko hop le")
        self.__odometer+= distance
    def __lf__(self, dif):
        return self.__odometer < dif.__odometer
    @staticmethod
    def validate_license_plate(plate):
        return len(plate) == 9 and plate.startswith("29")

class AutonomousFeature(ABC):
    def calculate_efficiency(self):
        return 95

class ElectricBus(BaseVehicle):
    def calculate_efficiency(self):
        bus = 100 - (self.odometer * 0.005)
        if bus < 50:
            return 50
        else: 
            return bus
    
class RoboBus(ElectricBus, AutonomousFeature):
    def calculate_efficiency(self):
        e_bus = ElectricBus.calculate_efficiency(self)
        e_auto = AutonomousFeature.calculate_efficiency(self)
        avg = (e_bus + e_auto) / 2
        return avg
vehicle = None
while True:
    print(
        """
1.Khởi tạo & đăng ký
2.Giả lập vận hành & kiểm tra hiệu xuất
        """
    )
    choice = input("Nhập lựa chọn: ")
    match choice:
        case "1":
            while True:
                plate = input("Nhap vao bien so xe, bat dau bang 29: ")
                if BaseVehicle.validate_license_plate(plate):
                    vehicle = RoboBus()
                    print("Bus MRO: ", RoboBus.__mro__)
                    break
                else: 
                    print("Bien so xe nhap sai")
        case "2":
            if vehicle == None:
                print("Chua co xe")
            else:
                try:
                    distance = float(input("Nhap so km di chuyen: "))
                    vehicle.drive(distance)
                    print("Tong quang duong:", vehicle.odometer)
                    print("Hieu suat:", vehicle.calculate_efficiency())
                except:
                    raise ValueError("Du lieu nhap vao ko hop le")
    