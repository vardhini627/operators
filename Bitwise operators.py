Python 3.14.6 (tags/v3.14.6:c63aec6, Jun 10 2026, 10:26:10) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #Bitwise
>>> # & (And)
>>> a=8
>>> b=5
>>> a&b
0
>>> 
>>> a=4
>>> b=7
>>> a&b
4
>>> bin(8)
'0b1000'
>>> bin(5)
'0b101'
>>> bin(4)
'0b100'
>>> bin(7)
'0b111'
>>> 
>>> # | (Or)
>>> a=7
>>> b=2
>>> a|b
7
>>> 
>>> a=6
>>> b=3
>>> a|b
7
>>> 
>>> #~ (negotiation)
>>> a=5
>>> -(a+1)
-6
>>> ~a
-6
>>> ~b
-4
>>> a=9
>>> ~a
-10
>>> c=4
>>> ~c
-5

# ^ (Xor)
a=9
b=4
a^b
13
a=2
b=6
a^b
4

#left shift (<<)
a=3
a<<4
48
b=5
b<<2
20

#right shift (>>)
a=8
a>>2
2
b=7
b>>1
3
c=5
c>>2
1
