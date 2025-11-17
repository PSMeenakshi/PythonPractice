#Sub() This substitutes the value

import re
namesRegex = re.compile(r'Agent \w+')
ml=namesRegex.sub('Redacted', 'Agent Alice gave the secret document to Agent Bob')
print(ml)
