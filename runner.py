import random

def check_partic(pos):
    return gtam[pos] == gtam_second[pos]

gtam = ['Rachel', 'Penguin', 'Simone', 'Mary']
gtam_second = list(gtam)

#First pass
random.shuffle(gtam)
print(gtam)

#Second pass
while check_partic(0) or check_partic(1) or  check_partic(2) or check_partic(3):
    random.shuffle(gtam_second)
    
print(gtam_second)
