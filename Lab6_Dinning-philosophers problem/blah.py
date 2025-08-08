class BMI:
    def __init__(self, weight, height):
        self.weight = weight
        self.height = height
  
    def getBMI(self) -> float:
        bmi = self.weight / (self.height  ** 2)
        return round(bmi * 100) / 100
  
    def getStatus(self) -> str:
        bmi = self.getBMI()
        status = "Obese"
        if bmi < 18.5:
            status = "Underweight"
        elif bmi < 25:
            status = "Normal"
        elif bmi < 30:
            status = "Overweight"
        return status