#print only even numbers from 1 to the entered number
num=int(input("Enter a number:  "))
for i in range(1,num+1):
    if i%2==0:
        print(i)