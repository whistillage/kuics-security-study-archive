cmp_str = [ 172, 243,  12,  37, 163,  16, 183,  37,  22, 198, 
  183, 188,   7,  37,   2, 213, 198,  17,   7, 197, 
    0]

# (input[i] * (-5)) % 256 = cmp_str[i]

res = []
for i in range(len(cmp_str)):
    # for chr_candidate in range(0, 256):
    #     if (chr_candidate * (-5)) % 256 == cmp_str[i]:
    #         res.append(chr_candidate)
    res.append((cmp_str[i] * 51) % 256)

print(res)
ans = ''.join(chr(c) for c in res)
print(ans)