class Rectangle:
    def __init__(self, width, height):
        """
        Конструктор класу Rectangle
        
        Args:
            width (float): ширина прямокутника
            height (float): висота прямокутника
        """
        self.width = width
        self.height = height
    
    def calculate_area(self):
        """
        Обчислює площу прямокутника
        
        Returns:
            float: площа прямокутника
        """
        return self.width * self.height
    
    def calculate_perimeter(self):
        """
        Обчислює периметр прямокутника
        
        Returns:
            float: периметр прямокутника
        """
        return 2 * (self.width + self.height)
    
    def is_square(self):
        """
        Перевіряє, чи є прямокутник квадратом
        
        Returns:
            bool: True якщо це квадрат, False якщо ні
        """
        return self.width == self.height
    
    def get_dimensions(self):
        """
        Повертає розміри прямокутника
        
        Returns:
            tuple: (ширина, висота)
        """
        return (self.width, self.height)
    
    def __str__(self):
        """
        Повертає рядкове представлення прямокутника
        """
        shape_type = "квадрат" if self.is_square() else "прямокутник"
        return f"{shape_type} {self.width}×{self.height} (площа: {self.calculate_area()}, периметр: {self.calculate_perimeter()})"
if __name__ == "__main__":
    rect1 = Rectangle(5, 10)
    print(rect1)
    print(f"Площа: {rect1.calculate_area()}")
    print(f"Периметр: {rect1.calculate_perimeter()}")
    print(f"Розміри: {rect1.get_dimensions()}")
    print(f"Чи є квадратом: {rect1.is_square()}")
    print()
    rect2 = Rectangle(7, 7)
    print(rect2)
    print(f"Площа: {rect2.calculate_area()}")
    print(f"Периметр: {rect2.calculate_perimeter()}")
    print(f"Розміри: {rect2.get_dimensions()}")
    print(f"Чи є квадратом: {rect2.is_square()}")
    print()
    
    # Створення ще одного прямокутника
    rect3 = Rectangle(3.5, 8.2)
    print(rect3)
    print(f"Площа: {rect3.calculate_area():.2f}")
    print(f"Периметр: {rect3.calculate_perimeter():.2f}")
