from tkinter import *
from random import *
from tkinter.font import *

dia_grid = []
    
for i in range (10) :
    line = []
    for j in range (17) :
        line.append(randint(1, 9))
    dia_grid.append(line)

    

window = Tk() 
window.title("사과게임") 
window.attributes('-fullscreen', True) 
window.resizable(False, False)

visit_list = []

for i in range(10) :
    line = []
    for j in range(17) :
        line.append(0)
    visit_list.append(line)

flag_first = True
sum_ = 0
plusminus = [1, -1]
ten_cnt = 0

def connect_reset() :
    print ("connect_reset")
    global sum_
    global flag_first
    global visit_list
    
    sum_ = 0
    sum_label.config(text = "sum : 0")
    flag_first = True
    print(flag_first)
    for i in range(10) :
        for j in range(17) :
            if visit_list[i][j] == 1 :
                visit_list[i][j] = 0
                btn[i][j].config(bg="SystemButtonFace")
    return 0

def ten() :
    print("ten")
    global ten_cnt
    global flag_first
    global sum_
    
    ten_cnt += 1

    a = "Ten_score : " + str(ten_cnt)
    Ten_score.config(text = a)

    sum_label.config(text = "sum : 0")
    
    for i in range(10) :
        for j in range(17) :
            if visit_list[i][j] == 1 :
                btn[i][j].config(image = None)
                btn[i][j].grid_forget()
    connect_reset()

def visited (y, x) :
    global flag_first
    global sum_
    global visit_list
    
    print(flag_first)
    if flag_first == True :
        print("flag_first")
        flag_first = False
        visit_list[y][x] = 1
        btn[y][x].config(background = "greenyellow")
        sum_ += dia_grid[y][x]
        a = "sum : " + str(sum_)
        sum_label.config(text = a)
        return 0 

    flag_visit = False

    for i in range (2) :
        if y + plusminus[i] >= 0 and y + plusminus[i] < 10 :
            if visit_list[y + plusminus[i]][x] == 1 :
                flag_visit = True
        if x + plusminus[i] >= 0 and x + plusminus[i] < 17 :
            if visit_list[y][x + plusminus[i]] == 1 :
                flag_visit = True

    if flag_visit == False :
        print("flag_visit")
        connect_reset()
        return 0

    visit_list[y][x] = 1
    sum_ += dia_grid[y][x]
    a = "sum : " + str(sum_)
    sum_label.config(text = a)
    btn[y][x].config(background = "greenyellow")
    if sum_ == 10 :
        print("ten")
        ten()
        return 0
    elif sum_ > 10 :
        print("more ten")
        connect_reset()
        return 0
    
    return 0
        

dia = PhotoImage(file = "Diamond.png").subsample(x = 14, y = 14)
dia1 = PhotoImage(file = "Diamond1.png").subsample(x = 14, y = 14)
dia2 = PhotoImage(file = "Diamond2.png").subsample(x = 14, y = 14)
dia3 = PhotoImage(file = "Diamond3.png").subsample(x = 14, y = 14)
dia4 = PhotoImage(file = "Diamond4.png").subsample(x = 14, y = 14)
dia5 = PhotoImage(file = "Diamond5.png").subsample(x = 14, y = 14)
dia6 = PhotoImage(file = "Diamond6.png").subsample(x = 14, y = 14)
dia7 = PhotoImage(file = "Diamond7.png").subsample(x = 14, y = 14)
dia8 = PhotoImage(file = "Diamond8.png").subsample(x = 14, y = 14)
dia9 = PhotoImage(file = "Diamond9.png").subsample(x = 14, y = 14)

dialist = [dia, dia1, dia2, dia3, dia4, dia5, dia6, dia7, dia8, dia9]

btn = []

btn_0_0 = Button(window, image=dialist[dia_grid[0][0]], command=lambda : visited(0, 0))
btn_0_1 = Button(window, image=dialist[dia_grid[0][1]], command=lambda : visited(0, 1))
btn_0_2 = Button(window, image=dialist[dia_grid[0][2]], command=lambda : visited(0, 2))
btn_0_3 = Button(window, image=dialist[dia_grid[0][3]], command=lambda : visited(0, 3))
btn_0_4 = Button(window, image=dialist[dia_grid[0][4]], command=lambda : visited(0, 4))
btn_0_5 = Button(window, image=dialist[dia_grid[0][5]], command=lambda : visited(0, 5))
btn_0_6 = Button(window, image=dialist[dia_grid[0][6]], command=lambda : visited(0, 6))
btn_0_7 = Button(window, image=dialist[dia_grid[0][7]], command=lambda : visited(0, 7))
btn_0_8 = Button(window, image=dialist[dia_grid[0][8]], command=lambda : visited(0, 8))
btn_0_9 = Button(window, image=dialist[dia_grid[0][9]], command=lambda : visited(0, 9))
btn_0_10 = Button(window, image=dialist[dia_grid[0][10]], command=lambda : visited(0, 10))
btn_0_11 = Button(window, image=dialist[dia_grid[0][11]], command=lambda : visited(0, 11))
btn_0_12 = Button(window, image=dialist[dia_grid[0][12]], command=lambda : visited(0, 12))
btn_0_13 = Button(window, image=dialist[dia_grid[0][13]], command=lambda : visited(0, 13))
btn_0_14 = Button(window, image=dialist[dia_grid[0][14]], command=lambda : visited(0, 14))
btn_0_15 = Button(window, image=dialist[dia_grid[0][15]], command=lambda : visited(0, 15))
btn_0_16 = Button(window, image=dialist[dia_grid[0][16]], command=lambda : visited(0, 16))
btn_1_0 = Button(window, image=dialist[dia_grid[1][0]], command=lambda : visited(1, 0))
btn_1_1 = Button(window, image=dialist[dia_grid[1][1]], command=lambda : visited(1, 1))
btn_1_2 = Button(window, image=dialist[dia_grid[1][2]], command=lambda : visited(1, 2))
btn_1_3 = Button(window, image=dialist[dia_grid[1][3]], command=lambda : visited(1, 3))
btn_1_4 = Button(window, image=dialist[dia_grid[1][4]], command=lambda : visited(1, 4))
btn_1_5 = Button(window, image=dialist[dia_grid[1][5]], command=lambda : visited(1, 5))
btn_1_6 = Button(window, image=dialist[dia_grid[1][6]], command=lambda : visited(1, 6))
btn_1_7 = Button(window, image=dialist[dia_grid[1][7]], command=lambda : visited(1, 7))
btn_1_8 = Button(window, image=dialist[dia_grid[1][8]], command=lambda : visited(1, 8))
btn_1_9 = Button(window, image=dialist[dia_grid[1][9]], command=lambda : visited(1, 9))
btn_1_10 = Button(window, image=dialist[dia_grid[1][10]], command=lambda : visited(1, 10))
btn_1_11 = Button(window, image=dialist[dia_grid[1][11]], command=lambda : visited(1, 11))
btn_1_12 = Button(window, image=dialist[dia_grid[1][12]], command=lambda : visited(1, 12))
btn_1_13 = Button(window, image=dialist[dia_grid[1][13]], command=lambda : visited(1, 13))
btn_1_14 = Button(window, image=dialist[dia_grid[1][14]], command=lambda : visited(1, 14))
btn_1_15 = Button(window, image=dialist[dia_grid[1][15]], command=lambda : visited(1, 15))
btn_1_16 = Button(window, image=dialist[dia_grid[1][16]], command=lambda : visited(1, 16))
btn_2_0 = Button(window, image=dialist[dia_grid[2][0]], command=lambda : visited(2, 0))
btn_2_1 = Button(window, image=dialist[dia_grid[2][1]], command=lambda : visited(2, 1))
btn_2_2 = Button(window, image=dialist[dia_grid[2][2]], command=lambda : visited(2, 2))
btn_2_3 = Button(window, image=dialist[dia_grid[2][3]], command=lambda : visited(2, 3))
btn_2_4 = Button(window, image=dialist[dia_grid[2][4]], command=lambda : visited(2, 4))
btn_2_5 = Button(window, image=dialist[dia_grid[2][5]], command=lambda : visited(2, 5))
btn_2_6 = Button(window, image=dialist[dia_grid[2][6]], command=lambda : visited(2, 6))
btn_2_7 = Button(window, image=dialist[dia_grid[2][7]], command=lambda : visited(2, 7))
btn_2_8 = Button(window, image=dialist[dia_grid[2][8]], command=lambda : visited(2, 8))
btn_2_9 = Button(window, image=dialist[dia_grid[2][9]], command=lambda : visited(2, 9))
btn_2_10 = Button(window, image=dialist[dia_grid[2][10]], command=lambda : visited(2, 10))
btn_2_11 = Button(window, image=dialist[dia_grid[2][11]], command=lambda : visited(2, 11))
btn_2_12 = Button(window, image=dialist[dia_grid[2][12]], command=lambda : visited(2, 12))
btn_2_13 = Button(window, image=dialist[dia_grid[2][13]], command=lambda : visited(2, 13))
btn_2_14 = Button(window, image=dialist[dia_grid[2][14]], command=lambda : visited(2, 14))
btn_2_15 = Button(window, image=dialist[dia_grid[2][15]], command=lambda : visited(2, 15))
btn_2_16 = Button(window, image=dialist[dia_grid[2][16]], command=lambda : visited(2, 16))
btn_3_0 = Button(window, image=dialist[dia_grid[3][0]], command=lambda : visited(3, 0))
btn_3_1 = Button(window, image=dialist[dia_grid[3][1]], command=lambda : visited(3, 1))
btn_3_2 = Button(window, image=dialist[dia_grid[3][2]], command=lambda : visited(3, 2))
btn_3_3 = Button(window, image=dialist[dia_grid[3][3]], command=lambda : visited(3, 3))
btn_3_4 = Button(window, image=dialist[dia_grid[3][4]], command=lambda : visited(3, 4))
btn_3_5 = Button(window, image=dialist[dia_grid[3][5]], command=lambda : visited(3, 5))
btn_3_6 = Button(window, image=dialist[dia_grid[3][6]], command=lambda : visited(3, 6))
btn_3_7 = Button(window, image=dialist[dia_grid[3][7]], command=lambda : visited(3, 7))
btn_3_8 = Button(window, image=dialist[dia_grid[3][8]], command=lambda : visited(3, 8))
btn_3_9 = Button(window, image=dialist[dia_grid[3][9]], command=lambda : visited(3, 9))
btn_3_10 = Button(window, image=dialist[dia_grid[3][10]], command=lambda : visited(3, 10))
btn_3_11 = Button(window, image=dialist[dia_grid[3][11]], command=lambda : visited(3, 11))
btn_3_12 = Button(window, image=dialist[dia_grid[3][12]], command=lambda : visited(3, 12))
btn_3_13 = Button(window, image=dialist[dia_grid[3][13]], command=lambda : visited(3, 13))
btn_3_14 = Button(window, image=dialist[dia_grid[3][14]], command=lambda : visited(3, 14))
btn_3_15 = Button(window, image=dialist[dia_grid[3][15]], command=lambda : visited(3, 15))
btn_3_16 = Button(window, image=dialist[dia_grid[3][16]], command=lambda : visited(3, 16))
btn_4_0 = Button(window, image=dialist[dia_grid[4][0]], command=lambda : visited(4, 0))
btn_4_1 = Button(window, image=dialist[dia_grid[4][1]], command=lambda : visited(4, 1))
btn_4_2 = Button(window, image=dialist[dia_grid[4][2]], command=lambda : visited(4, 2))
btn_4_3 = Button(window, image=dialist[dia_grid[4][3]], command=lambda : visited(4, 3))
btn_4_4 = Button(window, image=dialist[dia_grid[4][4]], command=lambda : visited(4, 4))
btn_4_5 = Button(window, image=dialist[dia_grid[4][5]], command=lambda : visited(4, 5))
btn_4_6 = Button(window, image=dialist[dia_grid[4][6]], command=lambda : visited(4, 6))
btn_4_7 = Button(window, image=dialist[dia_grid[4][7]], command=lambda : visited(4, 7))
btn_4_8 = Button(window, image=dialist[dia_grid[4][8]], command=lambda : visited(4, 8))
btn_4_9 = Button(window, image=dialist[dia_grid[4][9]], command=lambda : visited(4, 9))
btn_4_10 = Button(window, image=dialist[dia_grid[4][10]], command=lambda : visited(4, 10))
btn_4_11 = Button(window, image=dialist[dia_grid[4][11]], command=lambda : visited(4, 11))
btn_4_12 = Button(window, image=dialist[dia_grid[4][12]], command=lambda : visited(4, 12))
btn_4_13 = Button(window, image=dialist[dia_grid[4][13]], command=lambda : visited(4, 13))
btn_4_14 = Button(window, image=dialist[dia_grid[4][14]], command=lambda : visited(4, 14))
btn_4_15 = Button(window, image=dialist[dia_grid[4][15]], command=lambda : visited(4, 15))
btn_4_16 = Button(window, image=dialist[dia_grid[4][16]], command=lambda : visited(4, 16))
btn_5_0 = Button(window, image=dialist[dia_grid[5][0]], command=lambda : visited(5, 0))
btn_5_1 = Button(window, image=dialist[dia_grid[5][1]], command=lambda : visited(5, 1))
btn_5_2 = Button(window, image=dialist[dia_grid[5][2]], command=lambda : visited(5, 2))
btn_5_3 = Button(window, image=dialist[dia_grid[5][3]], command=lambda : visited(5, 3))
btn_5_4 = Button(window, image=dialist[dia_grid[5][4]], command=lambda : visited(5, 4))
btn_5_5 = Button(window, image=dialist[dia_grid[5][5]], command=lambda : visited(5, 5))
btn_5_6 = Button(window, image=dialist[dia_grid[5][6]], command=lambda : visited(5, 6))
btn_5_7 = Button(window, image=dialist[dia_grid[5][7]], command=lambda : visited(5, 7))
btn_5_8 = Button(window, image=dialist[dia_grid[5][8]], command=lambda : visited(5, 8))
btn_5_9 = Button(window, image=dialist[dia_grid[5][9]], command=lambda : visited(5, 9))
btn_5_10 = Button(window, image=dialist[dia_grid[5][10]], command=lambda : visited(5, 10))
btn_5_11 = Button(window, image=dialist[dia_grid[5][11]], command=lambda : visited(5, 11))
btn_5_12 = Button(window, image=dialist[dia_grid[5][12]], command=lambda : visited(5, 12))
btn_5_13 = Button(window, image=dialist[dia_grid[5][13]], command=lambda : visited(5, 13))
btn_5_14 = Button(window, image=dialist[dia_grid[5][14]], command=lambda : visited(5, 14))
btn_5_15 = Button(window, image=dialist[dia_grid[5][15]], command=lambda : visited(5, 15))
btn_5_16 = Button(window, image=dialist[dia_grid[5][16]], command=lambda : visited(5, 16))
btn_6_0 = Button(window, image=dialist[dia_grid[6][0]], command=lambda : visited(6, 0))
btn_6_1 = Button(window, image=dialist[dia_grid[6][1]], command=lambda : visited(6, 1))
btn_6_2 = Button(window, image=dialist[dia_grid[6][2]], command=lambda : visited(6, 2))
btn_6_3 = Button(window, image=dialist[dia_grid[6][3]], command=lambda : visited(6, 3))
btn_6_4 = Button(window, image=dialist[dia_grid[6][4]], command=lambda : visited(6, 4))
btn_6_5 = Button(window, image=dialist[dia_grid[6][5]], command=lambda : visited(6, 5))
btn_6_6 = Button(window, image=dialist[dia_grid[6][6]], command=lambda : visited(6, 6))
btn_6_7 = Button(window, image=dialist[dia_grid[6][7]], command=lambda : visited(6, 7))
btn_6_8 = Button(window, image=dialist[dia_grid[6][8]], command=lambda : visited(6, 8))
btn_6_9 = Button(window, image=dialist[dia_grid[6][9]], command=lambda : visited(6, 9))
btn_6_10 = Button(window, image=dialist[dia_grid[6][10]], command=lambda : visited(6, 10))
btn_6_11 = Button(window, image=dialist[dia_grid[6][11]], command=lambda : visited(6, 11))
btn_6_12 = Button(window, image=dialist[dia_grid[6][12]], command=lambda : visited(6, 12))
btn_6_13 = Button(window, image=dialist[dia_grid[6][13]], command=lambda : visited(6, 13))
btn_6_14 = Button(window, image=dialist[dia_grid[6][14]], command=lambda : visited(6, 14))
btn_6_15 = Button(window, image=dialist[dia_grid[6][15]], command=lambda : visited(6, 15))
btn_6_16 = Button(window, image=dialist[dia_grid[6][16]], command=lambda : visited(6, 16))
btn_7_0 = Button(window, image=dialist[dia_grid[7][0]], command=lambda : visited(7, 0))
btn_7_1 = Button(window, image=dialist[dia_grid[7][1]], command=lambda : visited(7, 1))
btn_7_2 = Button(window, image=dialist[dia_grid[7][2]], command=lambda : visited(7, 2))
btn_7_3 = Button(window, image=dialist[dia_grid[7][3]], command=lambda : visited(7, 3))
btn_7_4 = Button(window, image=dialist[dia_grid[7][4]], command=lambda : visited(7, 4))
btn_7_5 = Button(window, image=dialist[dia_grid[7][5]], command=lambda : visited(7, 5))
btn_7_6 = Button(window, image=dialist[dia_grid[7][6]], command=lambda : visited(7, 6))
btn_7_7 = Button(window, image=dialist[dia_grid[7][7]], command=lambda : visited(7, 7))
btn_7_8 = Button(window, image=dialist[dia_grid[7][8]], command=lambda : visited(7, 8))
btn_7_9 = Button(window, image=dialist[dia_grid[7][9]], command=lambda : visited(7, 9))
btn_7_10 = Button(window, image=dialist[dia_grid[7][10]], command=lambda : visited(7, 10))
btn_7_11 = Button(window, image=dialist[dia_grid[7][11]], command=lambda : visited(7, 11))
btn_7_12 = Button(window, image=dialist[dia_grid[7][12]], command=lambda : visited(7, 12))
btn_7_13 = Button(window, image=dialist[dia_grid[7][13]], command=lambda : visited(7, 13))
btn_7_14 = Button(window, image=dialist[dia_grid[7][14]], command=lambda : visited(7, 14))
btn_7_15 = Button(window, image=dialist[dia_grid[7][15]], command=lambda : visited(7, 15))
btn_7_16 = Button(window, image=dialist[dia_grid[7][16]], command=lambda : visited(7, 16))
btn_8_0 = Button(window, image=dialist[dia_grid[8][0]], command=lambda : visited(8, 0))
btn_8_1 = Button(window, image=dialist[dia_grid[8][1]], command=lambda : visited(8, 1))
btn_8_2 = Button(window, image=dialist[dia_grid[8][2]], command=lambda : visited(8, 2))
btn_8_3 = Button(window, image=dialist[dia_grid[8][3]], command=lambda : visited(8, 3))
btn_8_4 = Button(window, image=dialist[dia_grid[8][4]], command=lambda : visited(8, 4))
btn_8_5 = Button(window, image=dialist[dia_grid[8][5]], command=lambda : visited(8, 5))
btn_8_6 = Button(window, image=dialist[dia_grid[8][6]], command=lambda : visited(8, 6))
btn_8_7 = Button(window, image=dialist[dia_grid[8][7]], command=lambda : visited(8, 7))
btn_8_8 = Button(window, image=dialist[dia_grid[8][8]], command=lambda : visited(8, 8))
btn_8_9 = Button(window, image=dialist[dia_grid[8][9]], command=lambda : visited(8, 9))
btn_8_10 = Button(window, image=dialist[dia_grid[8][10]], command=lambda : visited(8, 10))
btn_8_11 = Button(window, image=dialist[dia_grid[8][11]], command=lambda : visited(8, 11))
btn_8_12 = Button(window, image=dialist[dia_grid[8][12]], command=lambda : visited(8, 12))
btn_8_13 = Button(window, image=dialist[dia_grid[8][13]], command=lambda : visited(8, 13))
btn_8_14 = Button(window, image=dialist[dia_grid[8][14]], command=lambda : visited(8, 14))
btn_8_15 = Button(window, image=dialist[dia_grid[8][15]], command=lambda : visited(8, 15))
btn_8_16 = Button(window, image=dialist[dia_grid[8][16]], command=lambda : visited(8, 16))
btn_9_0 = Button(window, image=dialist[dia_grid[9][0]], command=lambda : visited(9, 0))
btn_9_1 = Button(window, image=dialist[dia_grid[9][1]], command=lambda : visited(9, 1))
btn_9_2 = Button(window, image=dialist[dia_grid[9][2]], command=lambda : visited(9, 2))
btn_9_3 = Button(window, image=dialist[dia_grid[9][3]], command=lambda : visited(9, 3))
btn_9_4 = Button(window, image=dialist[dia_grid[9][4]], command=lambda : visited(9, 4))
btn_9_5 = Button(window, image=dialist[dia_grid[9][5]], command=lambda : visited(9, 5))
btn_9_6 = Button(window, image=dialist[dia_grid[9][6]], command=lambda : visited(9, 6))
btn_9_7 = Button(window, image=dialist[dia_grid[9][7]], command=lambda : visited(9, 7))
btn_9_8 = Button(window, image=dialist[dia_grid[9][8]], command=lambda : visited(9, 8))
btn_9_9 = Button(window, image=dialist[dia_grid[9][9]], command=lambda : visited(9, 9))
btn_9_10 = Button(window, image=dialist[dia_grid[9][10]], command=lambda : visited(9, 10))
btn_9_11 = Button(window, image=dialist[dia_grid[9][11]], command=lambda : visited(9, 11))
btn_9_12 = Button(window, image=dialist[dia_grid[9][12]], command=lambda : visited(9, 12))
btn_9_13 = Button(window, image=dialist[dia_grid[9][13]], command=lambda : visited(9, 13))
btn_9_14 = Button(window, image=dialist[dia_grid[9][14]], command=lambda : visited(9, 14))
btn_9_15 = Button(window, image=dialist[dia_grid[9][15]], command=lambda : visited(9, 15))
btn_9_16 = Button(window, image=dialist[dia_grid[9][16]], command=lambda : visited(9, 16))

btn_0 = [ btn_0_0, btn_0_1, btn_0_2, btn_0_3, btn_0_4, btn_0_5, btn_0_6, btn_0_7, btn_0_8, btn_0_9, btn_0_10, btn_0_11, btn_0_12, btn_0_13, btn_0_14, btn_0_15, btn_0_16]
btn_1 = [ btn_1_0, btn_1_1, btn_1_2, btn_1_3, btn_1_4, btn_1_5, btn_1_6, btn_1_7, btn_1_8, btn_1_9, btn_1_10, btn_1_11, btn_1_12, btn_1_13, btn_1_14, btn_1_15, btn_1_16]
btn_2 = [ btn_2_0, btn_2_1, btn_2_2, btn_2_3, btn_2_4, btn_2_5, btn_2_6, btn_2_7, btn_2_8, btn_2_9, btn_2_10, btn_2_11, btn_2_12, btn_2_13, btn_2_14, btn_2_15, btn_2_16]
btn_3 = [ btn_3_0, btn_3_1, btn_3_2, btn_3_3, btn_3_4, btn_3_5, btn_3_6, btn_3_7, btn_3_8, btn_3_9, btn_3_10, btn_3_11, btn_3_12, btn_3_13, btn_3_14, btn_3_15, btn_3_16]
btn_4 = [ btn_4_0, btn_4_1, btn_4_2, btn_4_3, btn_4_4, btn_4_5, btn_4_6, btn_4_7, btn_4_8, btn_4_9, btn_4_10, btn_4_11, btn_4_12, btn_4_13, btn_4_14, btn_4_15, btn_4_16]
btn_5 = [ btn_5_0, btn_5_1, btn_5_2, btn_5_3, btn_5_4, btn_5_5, btn_5_6, btn_5_7, btn_5_8, btn_5_9, btn_5_10, btn_5_11, btn_5_12, btn_5_13, btn_5_14, btn_5_15, btn_5_16]
btn_6 = [ btn_6_0, btn_6_1, btn_6_2, btn_6_3, btn_6_4, btn_6_5, btn_6_6, btn_6_7, btn_6_8, btn_6_9, btn_6_10, btn_6_11, btn_6_12, btn_6_13, btn_6_14, btn_6_15, btn_6_16]
btn_7 = [ btn_7_0, btn_7_1, btn_7_2, btn_7_3, btn_7_4, btn_7_5, btn_7_6, btn_7_7, btn_7_8, btn_7_9, btn_7_10, btn_7_11, btn_7_12, btn_7_13, btn_7_14, btn_7_15, btn_7_16]
btn_8 = [ btn_8_0, btn_8_1, btn_8_2, btn_8_3, btn_8_4, btn_8_5, btn_8_6, btn_8_7, btn_8_8, btn_8_9, btn_8_10, btn_8_11, btn_8_12, btn_8_13, btn_8_14, btn_8_15, btn_8_16]
btn_9 = [ btn_9_0, btn_9_1, btn_9_2, btn_9_3, btn_9_4, btn_9_5, btn_9_6, btn_9_7, btn_9_8, btn_9_9, btn_9_10, btn_9_11, btn_9_12, btn_9_13, btn_9_14, btn_9_15, btn_9_16]

btn.append(btn_0)
btn.append(btn_1)
btn.append(btn_2)
btn.append(btn_3)
btn.append(btn_4)
btn.append(btn_5)
btn.append(btn_6)
btn.append(btn_7)
btn.append(btn_8)
btn.append(btn_9)

label1 = Label(window, width = 6, height = 8)
label2 = Label(window, width = 15)
label3 = Label(window, width = 15)
label4 = Label(window, width = 15)

font = Font(size = 20)

Ten_score = Label(window, text = "Ten score = 0", font = font, width = 15)
sum_label = Label(window, text = "sum : 0", width = 15)

for i in range(10) :
    for j in range(17) :
        btn[i][j].config(image = dialist[dia_grid[i][j]])
        btn[i][j].grid(row = i + 1, column = j + 1)

label1.grid(row = 0, column = 0)
label2.grid(row = 4, column = 18)
label3.grid(row = 5, column = 18)
label4.grid(row = 6, column = 18)

Ten_score.grid(row = 4, column = 19)
sum_label.grid(row = 5, column = 19)



window.mainloop()
