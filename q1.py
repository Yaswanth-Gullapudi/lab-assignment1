st = str(input())
vc = 0
for i in st:
    if i.lower() in ["a","e","i","o","u"]:
        vc+=1

print(f"{vc} vowels and {len(st) - vc} consonants")