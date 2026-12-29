if __name__ == '__main__':
    x = int(input("Enter a number:"))
    y = int(input("Enter another number:"))
    z = int(input("Enter a third number:"))
    n = int(input("Enter the sum to exclude:"))
    result =  [[i,j,k]
      for i in range(0,x+1)
      for j in range(0,y+1)
      for k in range(0,z+1)
        if i + j + k != n]
    print(f"Result: {result}")