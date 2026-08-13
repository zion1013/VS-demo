class TemperatureConverter:
    def __init__(self, temperature):
        self.temperature = temperature

    def convert(self):
        if self.temperature[:1] == 'C':
            result = round((float(self.temperature[1:]) * 9/5) + 32,2)
            print(f"{self.temperature} degrees Celsius is converted to {result} degrees Fahrenheit")
        elif self.temperature[:1] == 'F':
            result2= round((float(self.temperature[1:]) - 32) * 5/9 ,2)
            print(f"{self.temperature} degrees Fahrenheit is converted to {result2} degrees Celsius")
        else:
            raise ValueError("Invalid input. Please enter the temperature with the correct 'C' or 'F' prefix.")


if __name__ == "__main__":
    while True:
        try:
            text=input("Please enter the temperature (e.g., C25 or F77): ")
            convert=TemperatureConverter(text)
            convert.convert()
        except ValueError as e:
            print(e)
        except KeyboardInterrupt:
            print("\nProgram interrupted by user.")
            break
        