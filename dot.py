# . character
import re
dotRegex = re.compile(r'.at')
ml=dotRegex.findall('The cat sat inside a hat')
print(ml)
                    
