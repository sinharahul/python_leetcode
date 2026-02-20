def print_all(str):
    n = len(str)
    i = 0
    while i < n:
        str1 = (str[0:i] + str[i+1:])
        print("str1="+str1)
        i+=1

print_all("rahul")