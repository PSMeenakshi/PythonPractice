#Regular expression

import re
phoneNum = re.compile(r'\d\d\d-\d\d\d-\d\d\d\d')
matchObject = phoneNum.search('My phone number us 180-888-5555')
print(matchObject.group())
