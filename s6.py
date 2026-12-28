a=[12,23,23,34,45,65]
t=23
for i in range(len(a)):
    if t==a[i]:
        print("Found at index", i)
c=0
for i in a:
    if i%2==0:
        c+=1
print("Count of even numbers:",c)
p=int(input("Enter a number:"))
if p in a:
    print("Found in the list")
else:
    print("Not found in the list")
l=max(a)
print("Maximum value in the list:", l)
r=min(a)
print("Minimum value in the list:", r)
re=a[5:0:-2]
print("Reversed list:", re)
a.sort()
print("Sorted list in ascending order:", a)

k=len(a)
for i in range(k):
    for j in range(0,k-i-1):
        if a[j] > a[j+1]:
            a[j], a[j+1] = a[j+1], a[j]
print("Sorted list in ascending order:", a)
for i in range(k):
    for j in range(0,k-i-1):
        if a[j] < a[j+1]:
            a[j+1], a[j] = a[j], a[j+1]
print("Sorted list in descending order:", a)
a.sort(reverse=True)
print("Sorted list in descending order:", a) 