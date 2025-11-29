# 2

# numbers = list(map(int, input("Enter your numbers: ").split(' ')))
# numbers = [i for i in numbers if i in (0,1,2)]
# list1 = [i for i in numbers if i in (1,2)]
# print(f'len numbers is {len(numbers)}\nnumbers is {numbers}\ndelete 0 {list1}')
# -------------------------------------------------------------------------------------------------------
# 3
# x = 'abcdefg'
# list_1 = [i for i in x]
# list_2 = [i for i in x[::-1]]
# list_3 = [i for i in x[::2]]
# list_4 = [i for i in x[1::2]]
# list_5 = [i for i in x[0:2]]
# list_6 = [i for i in x[-1]]
# list_7 = [i for i in x if i in "d"]
# list_8 = [i for i in x if i in "efg"]
# list_9 = [i for i in x if i in "de"]
# list_10 = [i for i in x[::-1] if i in "ed"]

# print(list_1)
# print(list_2)
# print(list_3)
# print(list_4)
# print(list_5)
# print(list_6)
# print(list_7)
# print(list_8)
# print(list_9)
# print(list_10)
# -------------------------------------------------------------------------------------------------------
# 4

# araji dzevy (def)
# def get_vowels(text):
#     vowels = "aeiouyAEIOUY"
#     return [i for i in text if i in vowels]

# text = input("Enter text: ")
# vowel_list = get_vowels(text)

# print("Vowel list:", vowel_list)
# print("List length:", len(vowel_list))


# erkrord dzevy ogtagorcelov (class)
# class VowelExtractor:
#     def __init__(self, text):
#         self.text = text
#         self.vowels = "aeiouy"

#     def extract(self):
#         return [c for c in self.text if c in self.vowels]

# text = input("Enter text: ").lower()
# obj = VowelExtractor(text)
# vowel_list = obj.extract()

# print("Vowel list:", vowel_list)
# print("List length:", len(vowel_list))
