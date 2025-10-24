large = int(input("Enter the largest number:"))
small = int(input("Enter the smallest number:"))
while small:
  store = small
  small = large % small
  large = store

print("The HCF is " + str(large))