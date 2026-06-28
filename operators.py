Python 3.14.6 (tags/v3.14.6:c63aec6, Jun 10 2026, 10:26:10) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#Operators
#Arthematic
a=7;b=4
print(a+b)
11
print(a-b)
3
print(a*b)
28
print(a//b)
1
print(a**b)
2401
print(/b)
SyntaxError: invalid syntax
print(a/b)
1.75
print(a%b)
3

#assignment
a=3
b=5
print(a+=b)
SyntaxError: invalid syntax
a+b
8
a+=b
a
8
b
5
b+=a
b
13
a-=3
a
5
b
13
a-=b
b
13
a
-8
a*=b
a
-104
b
13















a//=b
a
-8

a/=b
b
13
a%=b
a
12.384615384615385
b
13
b%=a
b
0.615384615384615


#comparison

a=5
print(a)
5
f=7
g=9
f>g
False
g>f
True
f<g
True
g<f
False
f<=g
True
g>=f
True
g<=f
False
f>=g
False
f!=g
True
g!=f
True
f==g
False
g==f
False

#logical
y=9
k=6
y<k and k>y
False
y<=k and k>=y
False
y!=k and y==k
False
y<k or k>y
False
y<=k or k>=y
False
y!=k or y==k
True
not True
False
not False
True
>>> 
>>> #identify
>>> 
>>> a=4
>>> type(a) is int
True
>>> type(a) is not int
False
>>> b=8.09
>>> type(b) is float
True
>>> type(b) is str
False
>>> c="codegnan"
>>> type(c) is str
True
>>> type(c) is not bool
True
>>> type(c) is complex
False
>>> d=a+7j
>>> type(d) is complex
True
>>> type(d) is str
False
>>> e=1
>>> type(e)is bool
False
>>> e= True
>>> type(e) is bool
True
>>> type(e)is not bool
False
>>> type(e) is str
False
>>> 
>>> #membership
>>> a=7,9,3,5,2
>>> 8 in a
False
>>> 9 in a
True
>>> 78 not in a
True
>>> 78 in a
False
