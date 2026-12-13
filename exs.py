class Calculator: #1
    def __init__(self, a, b):
        self.a = a
        self.b = b

    def add(self):
        return self.a + self.b

    def multiply(self):
        return self.a * self.b

    def subtract(self):
        return self.a - self.b

    def quotient(self):
        return self.a // self.b

    def remainder(self):
        return self.a % self.b

class StringManipulation: #2
    def __init__(self, words):
        self.words = words

    def total_words(self):
        return len(self.words)

    def count(self, some_word):
        return self.words.count(some_word)

    def words_of_length(self, length):
        return [w for w in self.words if len(w) == length]

    def words_start_with(self, char):
        return [w for w in self.words if w.startswith(char)]

    def longest_word(self):
        longest = self.words[0]
        for w in self.words:
            if len(w) > len(longest):
                longest = w
        return longest

    def palindromes(self):
        return [w for w in self.words if w == w[::-1]]


class Square(Shape): #3
    def __init__(self, side):
        super().__init__("Square")
        self.side = side
        self.compute_area()
        self.compute_perimeter()

    def compute_area(self):
        self.area = self.side * self.side

    def compute_perimeter(self):
        self.perimeter = 4 * self.side

class Time: #4
    def __init__(self, time):
        self.time = time

    def seconds_to_minutes(self):
        minutes = self.time // 60
        seconds = self.time % 60
        return f"{minutes} min {seconds} sec"

    def seconds_to_hours(self):
        hours = self.time // 3600
        minutes = (self.time % 3600) // 60
        seconds = self.time % 60
        return f"{hours} hrs {minutes} min {seconds} sec"

    def seconds_to_days(self):
        days = self.time // 86400
        hours = (self.time % 86400) // 3600
        minutes = (self.time % 3600) // 60
        seconds = self.time % 60
        return f"{days} days {hours} hrs {minutes} min {seconds} sec"