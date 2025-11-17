

"""

**************
*            *
*            *
*            *
*            *
**************

"""

def printBox(symbol, width, height):
    if len(symbol) != 1:
         raise Exception('"Symbol" should be a string of the length 1')
    if (width < 2) or (height < 2):
         raise Exception('"Width" and "Height" must be equal or greater than 2')
    print(symbol * width)       # Top border

    for i in range(height - 2):    # Middle rows
      print(symbol + (' ' *(width-2)) + symbol)
    print(symbol * width)         # Bottom border
   
printBox('*', 10, 5)

