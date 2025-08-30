one_line = []
with open('level1.in') as reader :
# with open('level1_full.in') as reader :
    nb = reader.readline()

    for _ in range(int(nb)):
        op = list(reader.readline().split())
        curr_op =0
        tab =[]
        for i in range(5):
            tab.append(reader.readline().split())
        max = 0
        for i,line in enumerate(tab):
            for j,val in enumerate(line):
                if val[0] == op[0]:
                    curr_op = 1
                    s=int(val[1:])
                    seq =[]
                    posx = i
                    posy = j
                    seq.append([i,j])
                    


                    



        print(tab)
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




    