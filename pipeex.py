import re
catRegex = re.compile(r'cat(erpiller|ch|astrophe|egory)')
match=catRegex.finditer('Catch me if you can catch the caterpiller')
for m in match:
    print(m.group())
