n=sorted(input().split('x'))
d=sorted(input().split('x'))
a,b,c,d,e=int(n[0]), int(n[1]),int(d[0]),int(d[1]),int(d[2])
o=sorted([a,b])
cd=sorted([c,d])
ce=sorted([e,c])
ed=sorted([e,d])
if o[0]>=cd[0] and o[1]>=cd[1]:
    print('да')
elif o[0]>=ce[0] and o[1]>=ce[1]:
    print('да')
elif o[0]>=ed[0] and o[1]>=ed[1]:
    print('да')
else:
    print('нет')