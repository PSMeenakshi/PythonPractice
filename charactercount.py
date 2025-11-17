import pprint

message = 'I Got job in NIELIT. Thank you universe.'
count= {}

for character in message.upper(): # Loop through each character in the message (converted to uppercase)
    count.setdefault(character,0)  # If the character is not already in the dictionary, add it with value 0
    count[character] = count[character] + 1

pprint.pprint(count)
