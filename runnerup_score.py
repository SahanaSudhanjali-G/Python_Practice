if __name__ == '__main__':
    n = int(input("Enter the number of elements in the array: "))
    arr = list(map(int, input("Enter the elements of the array separated by space: ").split()))
    largest = arr[0]
    second_largest = arr[0]
    for i in arr:
       if i > largest:
          second_largest = largest
          largest = i
       elif i < largest and i > second_largest:
           second_largest = i
    print("The runner-up score is:", second_largest)