cmp_arr = [173, 216, 203, 203, 157, 151, 203, 196, 146, 161, 
  210, 215, 210, 214, 168, 165, 220, 199, 173, 163, 
  161, 152,  76,   0]

# 연산 로직:
#   s = input()
#   for i in range(24):
#       s[i + 1] + s[i] == cmp_arr[i]
# 역연산 로직: 

res = [0]*24

for i in range(len(cmp_arr) - 2, -1, -1):
    res[i] = cmp_arr[i] - res[i+1]

print(res)
for c in res:
    print(chr(c), end='')