 def multiple(number):
    for i in range(1,11):
        print(i*number)

multiple(5)  

def char(a,b):
    seta=set(a)
    setb=set(b)
    x=seta & setb
    print(len(x))

import random

def guess(num):
    
   held=random.randint(1,10) 
   print(held)
   if(num>held):
        print("too big")
   elif(num<held):
        print("toosmall")
   else:
        print("super")
        
guess(1)