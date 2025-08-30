abd ="abdefghijklmnoprstvyz"
with open('level1.in') as reader :
# with open('level1_sub.in') as reader :
# with open('level1_full.in') as reader :
    nb = reader.readline()

    for _ in range(int(nb)):
        m,h,v,s,N = map(int,reader.readline().split())
        trajet = [int(a) for a in reader.readline().split()]
        print(m,h,v,s,N)
        print([0]*N)
        tot = 0
        index = 0
        tapaka = 0
        while trajet != [0]*N:
            if trajet[index] > 0:
                if tapaka == 0:
                    dep = (m +index)*v
                    
                    if trajet[index]>h: 
                        manapaka = h*s
                        tapaka = h
                    else :
                        manapaka = trajet[index]*s
                        tapaka = trajet[index]
                    tot += dep + manapaka
                    if tapaka  == h:
                        miverina = dep 
                        tot += miverina 
                    else: 
                        for i in range(index+1,N):
                            if trajet[i] > 0:
                                dep = (m+i)*v
                                if trajet[i]>h: 
                                    manapaka = h*s
                                    tapaka = h
                                else :
                                    manapaka = trajet[i]*s
                                    tapaka = trajet[index]

                                index = i

                                break

            break
        # with open('level1_full.out', 'a')as writer:
        #     writer.write(str(res)+ "\n")