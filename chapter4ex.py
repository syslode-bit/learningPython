#A.1 
s = 'shenanigan'
print(s[4] + ' ' + s[1])
print(s[-2]+' '+s[-1])
print(s[2:])
print((s[:6]+'\n') * 4 )
print(s)
print(s[::2])
print(s[::3])
print(s[::4])
print(s+'Type')
print(s[:6]+'Wabbite')

#A.2
s = 'Visit ykanetkar.com for online courses in programming'
s = s.replace('y','Y')
print(s)

# A.3
s = 'Light travels faster than sound. This is why some people appear bright until you hear them speak.'
s = s.replace('Light', 'LIGHT')
s = s.replace('sound','S0UND')
print(s)

w = 'Keep yourself warm'
print(w[-1:3])