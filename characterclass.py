# creating our own character class
import re

vowelRegex = re.compile(r'[aeiouAEIOU]')
ml=vowelRegex.findall('I got job in NIELIT, Thank you universe')
print(ml)
