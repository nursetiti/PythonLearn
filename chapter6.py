# 1

def getPentagonalNumber(n):
    maximumCharacteronAline = 10
    for i in range(n):
        pentNum = int((i+1)*((3*(i+1))-1)/2)
        print(pentNum, end=" ")
        if (i+1)%maximumCharacteronAline  == 0:
            print()

getPentagonalNumber(100)            

2
def sumDigits(n):
    TotalextractedNum = 0;
    print(n)
    while n > 0:
        
        extractedNum = n %10
        remainingNum = n //10
        n= remainingNum
        TotalextractedNum += extractedNum;
        
    print("Sum of all digits is ", TotalextractedNum)
sumDigits(eval(input("Enter a number")))
 
# 3 (Palindrome integer) Write the functions with the following headers:

def reverse(number):
      stringedNum = str(number)
      a="";
    #   reversed=""
      for i in (stringedNum):
          print(i)
          a = i+a;
      print(int(a))
      isPalindrome(int(a), number)

def isPalindrome(a, number):
    if a == number:
        print("The integer is a palindrome")
    else:
        print("The integer is not a palindrome")
        

reverse(int(input("Please enter an integer")))

# 5 :  (Sort three numbers) Write the following function to display three numbers in increasing order

# 6
#  (Display patterns) Write a function to display a pattern as follows:
# 1
# 2 1
# 3 2 1

def displayPattern(n):
    for i in range(1, n+1):
        for j in range(n, i-1, -1):
            print(format(" ","2s"), end=" ")
        for j in range(i,0,-1):
            print(format(j, "2d"), end=" ")
        print()
        
displayPattern(4)

# 12
def printChars(ch1, ch2, numberPerLine):
    codeCh1 = ord(ch1)
    n=0;
    codeCh2 = ord(ch2)
    for i in range(codeCh1, codeCh2+1,):
        print(chr(i), end=" ")
        n +=1;
        if n%numberPerLine== 0:
            print()
            
            
printChars('L','Z',5)