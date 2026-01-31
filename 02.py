numberLargest = int(input("Ënter the largest number"))
numberSmallest = int(input("Ënter the smallest number"))
while numberSmallest:
    numberStore = numberSmallest
    numberSmallest = numberLargest % numberSmallest
    numberLargest = numberStore

print("HCF is: " , numberLargest)
