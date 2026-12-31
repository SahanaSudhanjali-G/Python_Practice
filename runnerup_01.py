if __name__ == '__main__':
    n = int(input("Enter the number of elements in the array: "))
    arr = list(map(int, input("Enter the elements of the array separated by space: ").split()))
    highest = max(arr) #Finds the max value from the function
    while highest in arr:
        arr.remove(highest) #Removes the highest value
    runner_up = max(arr) #Finds the second largest from the given score
    print("Runner up:", runner_up)