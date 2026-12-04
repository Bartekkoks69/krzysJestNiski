# 1
total = 0

for codes in open("kody.txt", "r", encoding="utf-8").read().split():
    p = 1
    while any(len(set(codes[i::p]) - {"?"}) > 1 for i in range(p)):
        p += 1
    total += p

print(total)

# 2
# code = "".join(open("kody.txt", "r", encoding="utf-8").read().split())
#
# p = 1
# while any(len(set(code[i::p]) - {"?"}) > 1 for i in range(p)):
#     p += 1
#
# print(p)