import random
import time


def ver_torres(torres):
    print("Torre de Hanoi")
    print("A:", torres['A'])
    print("B:", torres['B'])
    print("C:", torres['C'])
    print("---------------")
    time.sleep(0.5)  


def mover(torres, de, a):
    disco = torres[de].pop()
    torres[a].append(disco)
    print("Moviendo disco", disco, "de", de, "→", a)
    ver_torres(torres)


def ordenar_hanoi(torres, cantidad):
    for d in range(1, cantidad+1):   
        for torre in torres:
            if d in torres[torre]:
            
                while torres[torre][-1] != d:
                    for aux in torres:
                        if aux != torre and aux != 'A':  
                            mover(torres, torre, aux)
                            break
             
                mover(torres, torre, 'A')
                break

if __name__ == "__main__":
    n = 5  
    discos = list(range(1, n+1))


    random.shuffle(discos)
    torres = {'A': [], 'B': [], 'C': []}
    for d in discos:
        torres[random.choice(['A', 'B', 'C'])].append(d)

    print("Estado inicial:")
    ver_torres(torres)

    ordenar_hanoi(torres, n)

    print("¡¡Listo!! Torres organizadas en A")
    print("A:", torres['A'])
    print("B:", torres['B'])
    print("C:", torres['C'])
