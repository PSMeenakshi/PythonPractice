#traceback text

import traceback
try:
    raise Exception('This is an error message')
except:
    errorfile = open('error_log.txt', 'a')
    errorfile.write(traceback.format_exc())
    errorfile.close()
print('The traceback was written in error_log.txt')    

#to check the file that was created
#import os
#os.getcwd()
#check in the folder returned above
