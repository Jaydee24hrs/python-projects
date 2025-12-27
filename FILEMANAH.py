#read function
'''handler=open('rard origin.txt')
print(handler.mode)
print(handler.read())
print(handler.seek(0))
print(handler.readline())'''
#write funtion
'''handler=open('rard origi.txt','w')
print(handler)
print(handler.write('lagos sweet die for life'))
print(handler.flush())
print(handler.writable,'lagos sweet die for life')
print(handler.writelines('lagos sweet die for life'))
# the write read funtion
handler=open('rard origi.txt','+r')'''
with open('rard origi.txt','r') as handler:
    for a in handler:
        print(a,end='')
