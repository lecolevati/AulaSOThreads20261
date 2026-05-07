import multiprocessing
import time
import random

def processamento(id, exp):
    j: int = 0
    base: int = 0
    res: int = 0
    print('Inicio do processamento',id)
    
    for j in range(8):
        base = random.randint(1, 10)
        res = base ** exp
        print (id,'==>',base,'^',exp,'=',res)
        time.sleep(0.1)
    print('Fim do processamento',id)

def main():
    i: int = 0
    proc: int = 0

    proc = 5
    # params: int = [0]*5
    params = [(0,0)]*proc

    for i in range(5):
        params[i] = (i, i + 2)

    with multiprocessing.Pool(processes=proc) as pool:
        # pool.map(processamento, params) #start
        pool.starmap(processamento, params)

if __name__ == '__main__':
    main()