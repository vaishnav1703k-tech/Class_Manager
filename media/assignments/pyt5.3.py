'''n=input().split()
l=""
for i in n:
    if len(i)>len(l):
        l=i
print(l)




11,12




n=input()
res=""
for i in n:
        res+=chr(ord(i)-32)
print(res)

n=input().split()
print(*n,sep="")


n=input()
p=n[::-1]
if n==p:
    print("Yes")
else:
    print("No")

n=input()
s=""
for i in n:
    if i not in ('a','e','i','o','u'):
        s+=i
    else:
        s+="*"
print(s)

n=input()
for i in n:
    if not i.isdigit():
        print("Invalid")

n=input()
d={}
for i in n:
    if i in d:
        d[i]+=1
    else:
        d[i]=1
print(max(d))
print(d)

n=input()
print(*set(n))

n=input().split()
p=[]
p.append(n[0])
for i in n[1:]:
    i=list(i)
    i[0]=i[0].upper()
    i=''.join(i)
    p.append(i)
print(*p)
    

n=input()
m=input()
for i in range(len(n)):
    if n[i]==m:
        print(i)
        
n=input().split()
print(*n[::-1])

n=input()
m=input()
if sorted(n)==sorted(m):
    print("anagrams")
else:
    print("not")
'''
