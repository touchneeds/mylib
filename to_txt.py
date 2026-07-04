log = open("a.txt",mode="a",encoding="utf-8")

for i in range(100):
    a=i
    print(a,file = log)
log.close()