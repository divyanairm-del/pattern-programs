n=int(input("enter the no of rows: "))
ascii=65
for i in range(n):
    for j in range(n-i-1):
        print(" ",end="")
    for j in range(i+1):
        print(chr(ascii),end=" ")
        ascii=ascii+1
    print()

#####letter pattern
word=input('enter a word ')
# length=len(word)
# for i in range(0,length):
#     for j in range(i+1):
#         print(word[j],end=" ")
#     print()
