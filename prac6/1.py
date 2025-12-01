n=input()
d=2*6.5
n=n.split('x')
if (int(n[0])**2+int(n[1])**2)**0.5<=d:
    print('да')
else:
    print('нет')