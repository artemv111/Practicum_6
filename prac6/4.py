n=input()
if (n[0] in 'aceg' and n[1] in '1357') or (n[0] in 'bdfh' and n[1] in '2468'):
        print('черный')
else:
    print('белый')