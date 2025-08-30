# with open('level1.in') as reader :
# with open('level1_sub.in') as reader :
abd ="abdefghijklmnoprstvyz"
with open('level1_full.in') as reader :
    nb = reader.readline()

    for _ in range(int(nb)):
        line = list(reader.readline().split())
        res = []
        for mot in line:
            new = ""
            for i,v in enumerate(mot):
                
                if i >0:
                    av = abd.index(i-1)
                    cur = 


                new += v    

      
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




    