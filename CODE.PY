secret_code = 15
access_key = 6
def bits(number, width=4):
    return format(number & ((1 << width) - 1), f"0{width}b")
print("secret code:", secret_code, "binary:", bits(secret_code))
print("access key:", access_key, "binary:", bits(access_key))
print("⭐⭐⭐⭐⭐1️⃣ bits and binary⭐⭐⭐⭐⭐")
print("binary numbers use only 0 and 1.")
print("secret code binary:", bits(secret_code))
print("access key binary:", bits(access_key))
and_result = secret_code & access_key
or_result = secret_code | access_key
print("⭐⭐⭐⭐⭐2️⃣and and or⭐⭐⭐⭐⭐")
print("and result:", and_result, "binary:", bits(and_result))
print("or result:", or_result, "binary:", bits(or_result))
print("and keeps only positions where both bits are 1.")
print("or keeps positions where at least one bit is 1.")
not_result = (~secret_code) & 0b1111
xor_result = secret_code ^ access_key
print("⭐⭐⭐⭐⭐3️⃣not and xor⭐⭐⭐⭐⭐")
print("not secret code within 4 bits:", not_result, "binary:", bits(not_result))
print("xor result:", xor_result, "binary:", bits(xor_result))
print("xor gives 1 when the compared bits are different.")
left_shift = secret_code << 1
right_shift = secret_code >> 1
print("⭐⭐⭐⭐⭐4️⃣ left shift and right shift⭐⭐⭐⭐⭐")
print("left shift result:", left_shift, "binary:", bits(left_shift, 5))
print("right shift result:", right_shift, "binary:", bits(right_shift))
print("left shift moves bits left. right shift moves bits right.")
xor_check = secret_code ^ 1
print("⭐⭐⭐⭐⭐5️⃣ odd or even with xor⭐⭐⭐⭐⭐")
print("secret code xor 1:", xor_check)
if xor_check == secret_code - 1:
    print("secret code is odd because xor with 1 reduced it by 1.")
else:
    print("secret code is even because xor with 1 increased it by 1.")
bit_count = secret_code.bit_count()
print("⭐⭐⭐⭐⭐6️⃣counting bits⭐⭐⭐⭐⭐")
print("number of 1 bits in secret code:", bit_count)
print("⭐⭐⭐⭐⭐summary⭐⭐⭐⭐⭐")
print("secret code:", secret_code, "binary:", bits(secret_code))
print("access key:", access_key, "binary:", bits(access_key))
print("and:", and_result)
print("or:", or_result)
print("not within 4 bits:", not_result)
print("xor:", xor_result)
print("left shift:", left_shift)
print("right shift:", right_shift)
print("1 bits count:", bit_count)