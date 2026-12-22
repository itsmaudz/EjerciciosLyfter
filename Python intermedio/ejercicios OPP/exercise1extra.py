class Rectangle:
    def __init__(self,width,height):
        if width < 0 or height < 0:
            raise ValueError(
                "Value has to be positive, try again"
            )

        self.width = width
        self.height = height

    def get_area(self):
        return self.width * self.height

    def get_perimeter(self):
        return 2 * (self.width + self.height)


def main():
    height = int(input('Enter height:  '))
    width = int(input('Enter width:  '))

    try:
        rectangle = Rectangle(width, height)

        print(rectangle.get_area())
        print(rectangle.get_perimeter())

    except ValueError as error:
        print(error)

if __name__ == "__main__":
    main()

