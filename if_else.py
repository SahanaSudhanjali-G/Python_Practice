#!/bin/python3

import math
import os
import random
import re
import sys



if __name__ == '__main__':
    n = int(input().strip())
    i = n 
if i%2 != 0:
    print("Weird")
elif i%2 == 0 and 2<= i <= 5:
   print("Not Weird")
elif i%2 == 0 and 6<= i <= 20: 
    print("Weird")
else:
    print("Not Weird")