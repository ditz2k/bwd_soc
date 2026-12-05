import time

preset_1 = [ [2,3,6,7], 1, 4, 5, 9]

preset_2 = [ [1, 2, 5, 6], [3, 4, 7, 8]]

preset_3 = [ 1, 2, 3, 4, 5, 6, 7, 8]


for group in preset_1:
    if isinstance(group, list):
        for screen in group:
            print(screen)
    else:
        print(group)

    

