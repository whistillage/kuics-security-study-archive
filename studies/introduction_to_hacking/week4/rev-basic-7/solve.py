cmp_str = [82, 223, 179,  96, 241, 139,  28, 181,  87, 209, 
  159,  56,  75,  41, 217,  38, 127, 201, 163, 233, 
   83,  24,  79, 184, 106, 203, 135,  88,  91,  57, 
   30,   0]

# 로직
# for i in range(31):
# 	cmp_str[i] == rotateLeft(input[i], i & 0b111) ^ i

res = []

def ror(val, r_bits, bit_size=8):
    # tmp1 = val >> r_bits
    # tmp2 = val << (bit_size - r_bits)
    # return (tmp1 + tmp2) % 2**bit_size
    return ((val >> r_bits) | (val << (bit_size - r_bits))) & (2**bit_size - 1)

for i in range(len(cmp_str)):
    res.append(ror(cmp_str[i]^i, i & 7))

for c in res:
    print(chr(c), end = '')