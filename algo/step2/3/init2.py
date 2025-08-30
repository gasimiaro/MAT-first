# with open('level1.in') as reader :
# with open('level1_sub.in') as reader :
with open('level1_full.in') as reader :
    nb = reader.readline()

    for _ in range(int(nb)):
        line = list(map(int,reader.readline().split()))
        bas_line = line.copy()
        total = sum(line)
        new =0
        line[0]= line[0]//2 if line[0]//2 <= line[0]*3//4 else line[0]
        line[1] += 1
        line[2] = 1 
        new = sum(line)
        while new < total:
            if bas_line[3]*2 >= line[3] +1:
                line[3] +=1
                new = sum(line)
                continue
            if bas_line[0]//2 <=line[0]+1 <= bas_line[0] *3 // 4 :
                line[0] += 1
                new = sum(line)
                continue
            if 1<=line[2]+1 <= bas_line[2]//2:
                line[2] += 1
                new = sum(line)
                continue
            if line[1]+1 > bas_line[1]:
                line[1] += 1
                new = sum(line)
                continue 
 
        print(line)
        res = " ".join([str(a) for a in line]) + "\n"
        # with open('level1_sub.out', 'a')as writer:
        with open('level1_full.out', 'a')as writer:
            writer.write(res)
                    


                    



        # tab.append()
        # c = reader.readline()
        # res = "tonga"
        # max = 0
        # for i in c:
        #     if i == ".":
        #         max = 0
        #         continue
        #     max += 1
        #     if max > min(k,m):
        #         res = "niverin-dalana"
        #         break
        # print(res)
        # with open('level1_full.out', 'a')as writer:
        #     writer.write(str(res)+ "\n")




    