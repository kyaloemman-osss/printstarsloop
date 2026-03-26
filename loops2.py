#python program to print a star pattern based on the number of rows specified by the user
#Get the number of rows from the user
n=int(input("Enter the number of rows: "))
#outer loop for each row
for i in range(1, n+1):
    #inner loop for printing stars in each row
    for j in range(1, i+1):
        print("*", end="")
    #move to the next line after printing each row
    print()