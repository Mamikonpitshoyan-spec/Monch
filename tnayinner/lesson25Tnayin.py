import math
class name_number:
    def __init__(self,total = 0):
        self.anun = input("Enter your name ").lower()
        self.total = total
    def kardal_texty(self):
        for ch in self.anun:
            if ch in code_numb:
                self.total += code_numb[ch]
    def haytni_anhayt(self):
        if math.sqrt(self.total)>= 5:
            return f"Anuny haytni e {self.total}"             
        else:
            return f"Anuny haytni che {self.total}"
   





code_numb = {
    'a': 1, 'j': 1, 's': 1,
    'b': 2, 'k': 2, 't': 2,
    'c': 3, 'l': 3, 'u': 3,
    'd': 4, 'm': 4, 'v': 4,
    'e': 5, 'n': 5, 'w': 5,
    'f': 6, 'o': 6, 'x': 6,
    'g': 7, 'p': 7, 'y': 7,
    'h': 8, 'q': 8, 'z': 8,
    'i': 9, 'r': 9
}


obj = name_number()
obj.kardal_texty()
print(obj.haytni_anhayt())