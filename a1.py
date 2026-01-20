#break

word=input("Enter any word:")
for i in word:
    if i=='a' or i=='e' or i=='o' or i=='u':
        print(i, "is a vowel")
        break
    else:
        print(i ,"is not a vowel")