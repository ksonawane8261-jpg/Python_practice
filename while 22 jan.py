#14.wap to extract only vowels and digits from the given string

s="hellopython123"
i=0
while i<=len(s)-1:
    if s[i] in 'aeiou' or s[i].isdigit():
        print(s[i],end=" ")
        i=i+1