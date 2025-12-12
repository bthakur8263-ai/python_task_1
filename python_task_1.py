#2 example of each data type

#1. Integer
i1 = 10
print('i1 value is =', i1, 'and i1 type is', type(i1))

i2 = -5
print('i2 value is =', i2, 'and i2 type is', type(i2))

#2. String
s1 = "Hello"
print('s1 value is =', s1, 'and s1 type is', type(s1))

s2 = 'World'
print('s2 value is =', s2, 'and s2 type is', type(s2))

#3. Float
f1 = 3.14
print('f1 value is =', f1, 'and f1 type is', type(f1))

f2 = -0.001
print('f2 value is =', f2, 'and f2 type is', type(f2))

#4. Boolean
b1 = False
print('b1 value is =', b1, 'and b1 type is', type (b1))

b2 = True
print('b2 value is =', b2, 'and b2 type is', type(b2))

#5. List
l1 = [1, 2, 3]
print('l1 value is =', l1, 'and l1 type is', type(l1))

l2 = ['a', 'b', 'c']
print('l2 value is =', l2, 'and l2 type is', type(l2))

#6. Dictionary
d1 = {'key1': 'value1', 'key2': 'value2'}
print('d1 value is =', d1, 'and d1 type is', type(d1))

d2 = {1: 'one', 2: 'two'}
print('d2 value is =', d2, 'and d2 type is', type(d2))

#7. Tuple
t1 = (1, 2, 3)
print('t1 value is =', t1, 'and t1 type is', type(t1))

t2 = ('x', 'y', 'z')
print('t2 value is =', t2, 'and t2 type is', type(t2))

#8. Set
set1 = {1, 2, 3}
print('set1 value is =', set1, 'and set1 type is', type(set1))

set2 = {'a', 'b', 'c'}
print('set2 value is =', set2, 'and set2 type is', type(set2))

#9. complex
c1 = 2 + 3j
print('c1 value is =', c1, 'and c1 type is', type(c1))

c2 = 5 - 4j
print('c2 value is =', c2, 'and c2 type is', type(c2))

#10. range
r1 = range(5)
print('r1 value is =', list(r1), 'and r1 type is', type(r1))

r2 = range(1, 10, 2)
print('r2 value is =', list(r2), 'and r2 type is', type(r2))

#11. bytes
b1 = bytes([65, 66, 67])
print('b1 value is =', b1, 'and b1 type is', type(b1))

b2 = bytes('hello', 'utf-8')
print('b2 value is =', b2, 'and b2 type is', type(b2))

#12. bytearray
ba1 = bytearray([65, 66, 67])
print('ba1 value is =', ba1, 'and ba1 type is', type(ba1))

ba2 = bytearray('hello', 'utf-8')
print('ba2 value is =', ba2, 'and ba2 type is', type(ba2))

#13. frozenset
fs1 = frozenset([1, 2, 3])
print('fs1 value is =', fs1, 'and fs1 type is', type(fs1))

fs2 = frozenset(['a', 'b', 'c'])
print('fs2 value is =', fs2, 'and fs2 type is', type(fs2))

#14. NoneType
n1 = None
print('n1 value is =', n1, 'and n1 type is', type(n1))

n2 = None
print('n2 value is =', n2, 'and n2 type is', type(n2))

#15. function
def func1():
    return "Hello"
print('func1 value is =', func1, 'and func1 type is', type(func1))

def func2(x):
    return x * x
print('func2 value is =', func2, 'and func2 type is', type(func2))

#16. method
class MyClass:
    def method1(self):
        return "Method called"
obj = MyClass()
print('method1 value is =', obj.method1, 'and method1 type is', type(obj.method1))

class AnotherClass:
    def method2(self, y):
        return y + 10
another_obj = AnotherClass()
print('method2 value is =', another_obj.method2, 'and method2 type is', type(another_obj.method2))

#17. module
import math
print('math module value is =', math, 'and math module type is', type(math))

import sys
print('sys module value is =', sys, 'and sys module type is', type(sys))

#18. class
class SampleClass:
    pass
print('SampleClass value is =', SampleClass, 'and SampleClass type is', type(SampleClass))
    
class AnotherSampleClass:
    def __init__(self):
        self.value = 42
print('AnotherSampleClass value is =', AnotherSampleClass, 'and AnotherSampleClass type is', type(AnotherSampleClass))

#19. type
type1 = type(123)
print('type1 value is =', type1, 'and type1 type is', type(type1))

type2 = type("abc")
print('type2 value is =', type2, 'and type2 type is', type(type2))

#20. memoryview
mv1 = memoryview(b'hello')
print('mv1 value is =', mv1, 'and mv1 type is', type(mv1))

mv2 = memoryview(bytearray(b'world'))
print('mv2 value is =', mv2, 'and mv2 type is', type(mv2))

#21. generator
def gen1():
    yield 1
    yield 2
    yield 3
g1 = gen1()
print('g1 value is =', g1, 'and g1 type is', type(g1))

def gen2():
    for i in range(5):
        yield i * i
g2 = gen2()
print('g2 value is =', g2, 'and g2 type is', type(g2))

#22. ellipsis
e1 = ...
print('e1 value is =', e1, 'and e1 type is', type(e1))

e2 = ...
print('e2 value is =', e2, 'and e2 type is', type(e2))

#23. NotImplementedType
ni1 = NotImplemented
print('ni1 value is =', ni1, 'and ni1 type is', type(ni1))

ni2 = NotImplemented
print('ni2 value is =', ni2, 'and ni2 type is', type(ni2))
