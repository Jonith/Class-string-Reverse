class MyString:

    def __init__(self, text):
        self.__text = text

    def reverse_string(self):
        return self.__text[::-1]

    def __str__(self):
        return self.__text


obj = MyString("Hello")

print("Original String:", obj)
print("Reversed String:", obj.reverse_string())