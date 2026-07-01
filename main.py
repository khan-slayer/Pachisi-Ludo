from tkinter import *
from PIL import ImageTk, Image

import random

root = Tk()
root.title('Pachisi')
root.geometry('1000x1000')
try:
    root.iconbitmap('ludo2.jpg')
except:
    pass

# Launcher window
player_names = {}
def show_launcher():
    launcher = Toplevel(root)
    launcher.title("Pachisi - Setup")
    launcher.geometry("450x480")
    launcher.configure(bg="#f5f5f5")
    
    # Title
    Label(launcher, text="Welcome to Pachisi!", font=("Helvetica", 18, "bold"), bg="#f5f5f5").pack(pady=(20, 10))
    
    # Player name entries
    Label(launcher, text="Player 1 Name (Red):", font=("Helvetica", 11, "bold"), bg="#f5f5f5", fg="red").pack(pady=(10, 2))
    player1_entry = Entry(launcher, font=("Helvetica", 11), justify="center")
    player1_entry.pack(pady=2)
    
    Label(launcher, text="Player 2 Name (Blue):", font=("Helvetica", 11, "bold"), bg="#f5f5f5", fg="blue").pack(pady=(10, 2))
    player2_entry = Entry(launcher, font=("Helvetica", 11), justify="center")
    player2_entry.pack(pady=2)
    
    Label(launcher, text="Player 3 Name (Green):", font=("Helvetica", 11, "bold"), bg="#f5f5f5", fg="green").pack(pady=(10, 2))
    player3_entry = Entry(launcher, font=("Helvetica", 11), justify="center")
    player3_entry.pack(pady=2)
    
    Label(launcher, text="Player 4 Name (Yellow):", font=("Helvetica", 11, "bold"), bg="#f5f5f5", fg="#d4a017").pack(pady=(10, 2))
    player4_entry = Entry(launcher, font=("Helvetica", 11), justify="center")
    player4_entry.pack(pady=2)
    
    # Start game button
    def start_game():
        global player_names
        player_names = {
            'red': player1_entry.get() or "Player 1",
            'blue': player2_entry.get() or "Player 2",
            'green': player3_entry.get() or "Player 3",
            'yellow': player4_entry.get() or "Player 4"
        }
        update_info_frame()
        launcher.destroy()  # Close launcher window
        next_turn()
    
    Button(launcher, text="Start Game", command=start_game, bg="#4CAF50", fg="white", font=("Helvetica", 14, "bold"), padx=20, pady=5).pack(pady=(25, 20))

def update_info_frame():
    info_label = Label(info_frame, text=f"Players:\nRed: {player_names['red']}\nBlue: {player_names['blue']}\nGreen: {player_names['green']}\nYellow: {player_names['yellow']}", bg='red', fg='white', font=('Helvetica', 12, 'bold'))
    info_label.grid(row=4, column=0, pady=10)

# configuring weights of column 1 and column 0
root.grid_columnconfigure(0,weight=3, uniform='equal')
root.grid_columnconfigure(1,weight=1,  uniform='equal')
root.grid_rowconfigure(0,weight=1)


# creating frames: board frame covers 75 percent of the window
board_frame = Frame(root,bg='cyan' )
board_frame.grid(row=0, column= 0, sticky='nsew')
info_frame = Frame(root, bg='red' )
info_frame.grid(row = 0 , column =1, sticky='nsew', padx=20)

# creating a widget for the board
board_canvas = Canvas(board_frame, width =750, height=750, bg='white')
board_canvas.grid(row=0, column=0, sticky="nsew")

# info frame colour pieces escaoed info
red = Label(info_frame, text= 'RED:0',bg='red', fg='black', font=('Helvetica', 15,'bold') )
blue = Label(info_frame, text= 'BLUE:0',bg='red', fg='black', font=('Helvetica', 15,'bold') )
green = Label(info_frame, text= 'GREEN:0',bg='red', fg='black', font=('Helvetica', 15,'bold') )
yellow = Label(info_frame, text= 'YELLOW:0',bg='red', fg='black', font=('Helvetica', 15,'bold') )
red.grid(row=6, column=0, pady=4)
blue.grid(row=7, column=0, pady=4)
green.grid(row=8, column=0, pady=4)
yellow.grid(row=9, column=0, pady=4)
paschisi =Label(info_frame, text= 'PACHISI',bg='red', fg='black', font=('Helvetica', 19,'bold') )
paschisi.grid(row=10,column=0, pady=15)


# making the boad lines 
# board is 15x15, cell size is 50 by 50

cell_size= 50

#drawing horizontal lines
for row in range (16): #16 lines will be made 
    
    y = row*cell_size
    board_canvas.create_line(0,y,750,y, fill='black')

# drawing vertical lines
for col in range (16): #16 lines will be made 
   
    x = col*cell_size
    board_canvas.create_line(x,0,x,750, fill='black')
    
# colouring board
for row in range(15):
    xa = row*cell_size #initial x cooridnate
    xb = (row+1)*cell_size #final x cooridnate
    for col in range(15):
        ya= col*cell_size # initial y cooridnate
        yb = (col+1)*cell_size #final y coordinate
        colour = 'grey'
        # home boxes colours assignment
        if col in(0,1,2,3,4,5):
            if row in (0,1,2,3,4,5):
                colour = 'green'

            elif row in (9,10,11,12,13,14):
                colour = 'blue'
                
            
        elif col  in (9,10,11,12,13,14):
            if row in (0,1,2,3,4,5):
                colour = 'yellow'
                
            elif row in (9,10,11,12,13,14):
                colour = 'red'
        
        #escape side and starting position colours
        if ((row, col) == (6,1)) or (row ==7 and col in (1,2,3,4,5)):
            colour = 'green'
        elif ((row, col) == (1,8)) or (col ==7 and row in (1,2,3,4,5)):  
            colour = 'yellow'
        elif ((row, col) == (8,13)) or (row ==7 and col in (9,10,11,12,13)):
            colour = 'red'
        elif ((row, col) == (13, 6)) or (col == 7 and row in (9,10,11,12,13)):
            colour = 'blue'
        # (x1,y1)= (ya,xa) and (x2,y2)= (yb,xb)
        board_canvas.create_rectangle(ya ,xa   ,yb,  xb, fill=colour) #row is y axis and col is x axis

# creating South to West arrow
def drawarrow(x1,y1,x2,y2, direction):
    if direction == 'top':
        board_canvas.create_polygon(x1,y1, x2,y1 , (x1+x2)//2,y1-10, fill='black',outline='black')
    elif direction == 'bottom':
        board_canvas.create_polygon(x1,y2, x2,y2 , (x1+x2)//2,y2+10, fill='black',outline='black')    
    elif direction == 'right':
        board_canvas.create_polygon(x2,y1, x2,y2 , x2+10,(y1+y2)//2, fill='black',outline='black') 
    else:
       board_canvas.create_polygon(x1,y1, x1,y2 , x1-10,(y1+y2)//2, fill='black',outline='black')          
    if direction in ('top', 'bottom'): #half x values
        board_canvas.create_line((x1+x2)//2,y1,(x1+x2)//2,y2,fill='black',width=3)
        # board_canvas.create_line(x1,y1,x1,y2,fill='blue',width=3)
    else: #y values
        # board_canvas.create_line(x1,y1,x2,y1,fill='blue',width=3)
        board_canvas.create_line(x1,(y1+y2)//2,x2,(y1+y2)//2,fill='black',width =3)



drawarrow(20,325,30,435, 'top')    
drawarrow(720,315,730,425, 'bottom')    
drawarrow(320,20,420,30, 'right')    
drawarrow(330,720,430,730, 'left')

# creating dictionary of colours, info about pieces stored as a list in dictionary's value/item
pieces = {
    'red': [{'number': i, 'inGame': False, 'position': (8,13), 'finished': False, 'piece_ID': 'R'+str(i), 'startPosition':(650,400), 'turn':False, 'colour':'red'} for i in range(4)],
    'blue': [{'number': i, 'inGame': False, 'position': (13,6), 'finished': False, 'piece_ID': 'B'+str(i), 'startPosition':(300,650),'turn':False, 'colour':'blue'} for i in range(4)],
    'yellow': [{'number': i, 'inGame': False, 'position': (1,8), 'finished': False, 'piece_ID': 'Y'+str(i), 'startPosition':(400,50), 'turn':False, 'colour':'yellow'} for i in range(4)],
    'green': [{'number': i, 'inGame': False, 'position': (6,1), 'finished': False, 'piece_ID': 'G'+str(i),  'startPosition':(50,300), 'turn':False, 'colour':'green'} for i in range(4)],
}

# list for home positions for the pieces
home_positions = {'red': [(500, 500), (650, 500), (500, 650), (650, 650)],       
    'blue': [(50, 500), (200, 500), (50, 650), (200, 650)],  
    'yellow': [(500,50), (650, 50), (500, 200), (650, 200)],
    'green': [(50,50), (200, 50), (50, 200), (200, 200)] }

startPos ={'red':(8,13), 'blue':(13,6), 'yellow':(1,8), 'green':(6,1)}



# Function to hide overlapping pieces
def hide_overlapping_pieces(my_col):
    # x, y = current_piece['position']  # Get the current piece's position
    # current_colour = current_piece['colour']

    # Check all other pieces
    for colour, piece_list in pieces.items():
        if colour != my_col:  # Skip pieces of the current player
            for other_piece in piece_list:
                if other_piece['inGame']:  # in game
                    # Lower the other piece so it's hidden
                    board_canvas.tag_lower(other_piece['piece_ID'])

# Function to restore all pieces
def show_all_pieces():
    for colour, piece_list in pieces.items():
        for piece in piece_list:
            # Bring all pieces to the top
            board_canvas.tag_raise(piece['piece_ID']) #function called after every turn

# function to show pieces 
show_all =Button(info_frame, text= 'All',bg='red', fg='black', font=('Helvetica', 11,'bold'),command=show_all_pieces )
show_red = Button(info_frame, text= 'Red',bg='red', fg='black', font=('Helvetica', 11,'bold'), command=lambda: hide_overlapping_pieces('red')) 
show_blue = Button(info_frame, text= 'Blue',bg='red', fg='black', font=('Helvetica', 11,'bold'), command=lambda: hide_overlapping_pieces('blue') )
show_green = Button(info_frame, text= 'Green',bg='red', fg='black', font=('Helvetica', 11,'bold'), command=lambda: hide_overlapping_pieces('green') )
show_yellow = Button(info_frame, text= 'Yellow',bg='red', fg='black', font=('Helvetica', 11,'bold'), command=lambda: hide_overlapping_pieces('yellow') )
show_all.grid(row=11,column=0,pady=2)
show_red.grid(row=12, column=0, pady=2)
show_blue.grid(row=13, column=0, pady=2)
show_green.grid(row=14, column=0, pady=2)
show_yellow.grid(row=15, column=0, pady=2)

# fuctions for moving to next turn
turn = ['red','blue','green','yellow'] 
current_index =0
def next_turn():
    global current_index
    current_player = turn[current_index]  #gets current colour
    thiscolour = pieces[current_player] #gets the pieces list
    label_update('Now it is '+current_player+"'s turn")
    # hide_overlapping_pieces(current_player)
    show_all_pieces()
    for thispiece in thiscolour:
        thispiece['turn'] = True
        # Hide overlapping pieces for the current player's pieces
        if thispiece['inGame']:
            pass
            # hide_overlapping_pieces(thispiece)
    
    current_index +=1
    if current_index ==4:
        current_index =0
    # print ('current index:', current_index)    
       
def resetTurn():
    global current_index
    global dice_num
    if dice_num == 6:  # Player rolls again on a six
        dice_num = 0  # Reset dice_num but do not change the turn
        b.config(state='normal')  # Enable the dice button for the same player
        return
    if current_index==0: #out of bound check
        previndex =3
    else:
        previndex = current_index-1
    current_player = turn[previndex]
    thiscolour = pieces[current_player]
    for thispiece in thiscolour: #reset turn flag
        thispiece['turn'] = False
    # print ('prev index ', previndex, 'and current:', current_index)    
    
    # Show all pieces after the move
    show_all_pieces() 

    next_turn()
    b.config(state='normal')
    # next_button.config(state='disabled')
    dice_num =0


# next turn button
# next_button = Button(info_frame, text = 'NEXT', font=('Arial', 14, 'bold'), command =resetTurn)
# next_button.grid(row=3, column=0, pady=15) 


# to display game information
colour_label = Label(info_frame, text='', bg='red', fg='black', font=('Helvetica',12,'bold'))
colour_label.grid(row=2, column =0,pady=10)
def label_update(colour):
    global colour_label
    
    colour_label.config(text=colour)



# function that automatically goes to next turn if no move possible
def check_noMove():
    global current_index
    col = turn[current_index-1] #current index is pointing to next player's turn
    thiscolour = pieces[col]
    flag = True
    for thisPiece in thiscolour:
        if thisPiece['inGame']:
            flag= False
            return 
    if dice_num!=6: #with 6 you can bring in a piece
        resetTurn()
        # d.config(text=' -',)
# lets roll the dice

def dnum(i):
    if i == '\u2680':
        return 1
    elif i == '\u2681':
        return 2
    elif i == '\u2682':
        return 3
    elif i == '\u2683':
        return 4
    elif i == '\u2684':
        return 5
    elif i == '\u2685':
        return 6


#function that randomly rolls the dice

def diceroll():
    global current_index
    global dice_num
    d1=random.choice(dice)
    d.config(text=d1)
    dice_num= dnum(d1)
    b.config(state='disabled') #so that dice can't be rolled again

    if dice_num==6:
        # b.config(state='normal')
        pass
    else:
    #     b.config(state='disabled')
        check_noMove()
    
    # for auto move when only 1 piece moveable
    if current_index==0: #out of bound check
        a =4
    else:
        a = current_index    
    current_colour = turn[a-1] #a points to next player
    piece_list = pieces[current_colour] 
    count =0
    for thispiece in piece_list:
        if thispiece['inGame']==False:
            count+=1
        else:
            x,y=thispiece['position']
            tp = thispiece
                
    if count ==3: #only 1 piece is in ingame so auto move
        if dice_num!=6:
            # print (tp['position'])
        
            move(x,y,tp)
            resetTurn()     
    
    
            
    

    return dice_num

    

#dice faces
dice=['\u2680', '\u2681', '\u2682', '\u2683', '\u2684', '\u2685']

#Label of the dice (used text = ''' so that the dice is there on the screen when launched)
d = Label(info_frame,text='\u2680',font=("Helvetica",150), bg ='red')

d.grid(row=0,column=0, padx=20)
#Button to roll the dice
b = Button(info_frame,text="Roll!", command=diceroll,padx=20,pady=20,bg="Black",fg="White")
b.grid(row=1 , column =0 ,pady=1)




# function to eliminate piece
def removePiece(x,y,tp):
    if (x,y) not in ((8,13),(13,6),(1,8),(6,1)): #safe position locations
        count =0
        for colour, colourPieces in pieces.items():
            if tp['colour'] != colour:
                for thispiece in colourPieces:
                    if (x,y) == thispiece['position']:
                        count+=1
                        remPiece = thispiece

        if count ==1: #only 1 piece overlaps
            x1,y1 = home_positions[remPiece['colour']][remPiece['number']]
            
            
            board_canvas.coords(remPiece['piece_ID'],x1,y1,x1+50,y1+50) #move to home postion
            remPiece['inGame']= False 
            
            label_update(tp['colour']+'removes'+remPiece['colour'])#show on the screen
            remPiece['position']= startPos[remPiece['colour']]


# funtion to check if game is over
def declare_winner(winning_color):
    root.destroy()  # Close the main game window
    
    # Create a new window for the winner announcement
    
    winner_window = Tk()
    winner_window.title("Game Over!")
    winner_window.geometry("650x450")
    winner_window.configure(bg='cyan')

    winner_label = Label(
        winner_window,
        text=f"Congratulations! {'red'.capitalize()} Wins!",
        font=("Arial", 24, "bold"),
        fg='red',
        pady=20, bg='cyan'
    )
    winner_label.grid(row=0, column=0, pady=10)

    # Add a button to exit
    exit_button = Button(
        winner_window,
        text="Exit",
        font=("Arial", 16),
        command=winner_window.destroy,
        padx=20,
        pady=10, bg='cyan'
    )
    exit_button.grid(row=1, column =0 ,pady=20)
    game_name = Label(winner_window, text= 'PACHISI', font=('Helvetica',20,'bold'), fg='black', bg='cyan')

    names= Label(winner_window, text= 'A PROJECT BY ABDULLAH, MAHAD & RASHAD', font=('Helvetica',20,'bold'), fg='black', bg='cyan')

    names.grid(row=4,column=0, pady=10)
    game_name.grid(row=3, column =0, pady=10)
    winner_window.mainloop()
    
    # winner_window.mainloop()
def game_over():
    for color, color_pieces in pieces.items():
        if all(piece['finished'] for piece in color_pieces):  # All pieces finished
            declare_winner(color)
            return True
    return False
  
# function for movement inside victory zone
def move_yellow(x,y,tp):
    global dice_num
    if (x,y) != (5,7):
        x+=1
        board_canvas.move(tp['piece_ID'],0,50)
    else: #piece escapes    
        tp['finished'] = True
        board_canvas.coords(tp['piece_ID'], 350,350,400,400) #moves to center
        label_update("One of yellow's piece has won")
        this_pieces = pieces['yellow']
        num =0
        for x in this_pieces:
            if x['finished']:
                num+=1
        yellow.config(text='YELLOW'+': '+str(num))
        game_over()
        # dice_num = 0
        return -1,-1,0
    return x,y, -1  
def move_blue(x,y,tp):
    global dice_num
    if (x,y) != (9,7):
        x-=1
        board_canvas.move(tp['piece_ID'],0,-50)
    else: #piece escapes    
        tp['finished'] = True
        board_canvas.coords(tp['piece_ID'], 350,350,400,400) #moves to center
        label_update("One of blue's piece has won")
        this_pieces = pieces['blue']
        num =0
        for x in this_pieces:
            if x['finished']:
                num+=1
        blue.config(text='BLUE'+': '+str(num))
        game_over()
        # dice_num =0 
        return -1,-1,0
    return x,y, -1 
def move_red(x,y,tp):
    global dice_num
    if (x,y) != (7,9):
        y-=1
        board_canvas.move(tp['piece_ID'],-50,0)
    else: #piece escapes    
        tp['finished'] = True
        board_canvas.coords(tp['piece_ID'], 350,350,400,400) #moves to center
        label_update("One of red's piece has won")
        this_pieces = pieces['red']
        num =0
        for x in this_pieces:
            if x['finished']:
                num+=1
        red.config(text='RED'+': '+str(num))
        game_over()
        # dice_num=0
        return -1,-1,0
    return x,y, -1    
def move_green(x,y,tp):
    global dice_num
    if (x,y) != (7,5):
        y+=1
        board_canvas.move(tp['piece_ID'],50,0)
    else: #piece escapes    
        tp['finished'] = True
        board_canvas.coords(tp['piece_ID'], 350,350,400,400) #moves to center
        label_update("One of green's piece has won")
        game_over()
        this_pieces = pieces['green']
        num =0
        for x in this_pieces:
            if x['finished']:
                num+=1
        green.config(text='GREEN'+': '+str(num))
        # dice_num=0
        return -1,-1, 0
    return x,y, -1   
    
# move functions definition
def moveright(x,y, tp):
    if x==6 and y ==5:
        #move to (5,6)
        x = 5
        y= 6
        # board_canvas.move(tp['piece_ID'],-50,50)
        board_canvas.move(tp['piece_ID'],50,-50)
    else:
        y+=1
        # board_canvas.move(tp['piece_ID'],0,50)
        board_canvas.move(tp['piece_ID'],50,0)
    # tp['position']= (x,y)
    return x,y  

def moveleft(x,y,tp):
    if x==8 and y ==9:
        #move to (9,8)
        x = 9
        y= 8
        # board_canvas.move(tp['piece_ID'],50,-50)
        board_canvas.move(tp['piece_ID'],-50,50)
    else:
        #x,y-1
        y +=-1
        # board_canvas.move(tp['piece_ID'],0,-50)
        board_canvas.move(tp['piece_ID'],-50,0)
    # tp['position']= (x,y) 
    return x,y 

def movedown(x,y,tp):
    if x==5 and y ==8:
        #move to (6,9)
        x = 6
        y= 9
        board_canvas.move(tp['piece_ID'],50,50)
    else:
        #x+1,y
        x +=1
        # board_canvas.move(tp['piece_ID'],50,0)
        board_canvas.move(tp['piece_ID'],0,50)
    # tp['position']= (x,y) 
    return x,y      
def moveup(x,y,tp):
    if x==9 and y ==6:
        #move to (8,5)
        x= 8 
        y =5
        board_canvas.move(tp['piece_ID'],-50,-50)
    else:
        #x-1,y
        x -=1 
        # board_canvas.move(tp['piece_ID'],-50,0)
        board_canvas.move(tp['piece_ID'],0,-50)
    # tp['position']= (x,y)  
    return x,y    
def move(x,y,tp):
    global b
    #move right
    global dice_num
    

    z =-2
    while dice_num >0:
        if (((x, y) == (7,0)) or (x ==7 and y in (1,2,3,4,5))) and tp['colour'] == 'green': #move green home
            x,y,z= move_green(x,y,tp) 
            
        elif  (((x,y) == (0,7)) or (y ==7 and x in (1,2,3,4,5)))and tp['colour'] == 'yellow': 
            x,y,z = move_yellow(x,y,tp)
            
        elif (((x,y) == (7,14)) or (x ==7 and y in (9,10,11,12,13)))and tp['colour'] == 'red':
            x,y,z= move_red(x,y,tp)
            
        elif (((x,y) == (14, 7)) or (y == 7 and x in (9,10,11,12,13)))and tp['colour'] == 'blue':
            x,y, z= move_blue(x,y,tp)   
                

        elif ((x == 6 and y in (0,1,2,3,4,5,9,10,11,12,13)) or (x ==0 and y in (6,7))):
            x,y =moveright(x,y,tp)
        elif ((x == 8 and y in (1,2,3,4,5,9,10,11,12,13,14)) or (x ==14 and y in (7,8))):
            x,y =moveleft(x,y,tp)
        elif ((y == 6 and x in (1,2,3,4,5,9,10,11,12,13,14)) or (y ==0 and x in (7,8))):
            x,y =moveup(x,y,tp)
            
        elif ((y == 8 and x in (0,1,2,3,4,5,9,10,11,12,13)) or (y ==14 and x in (6,7))):
            x, y =movedown(x,y,tp)

        if z ==0: #on piece escape
            # print('z:', z)
            dice_num=0
            return    
        print (current_index)
        dice_num-=1 
        tp['position']= (x,y) 
        # Hide overlapping pieces
        # hide_overlapping_pieces(tp)
    #after move played, check if kill is possible    
    removePiece(x,y,tp)
    # dice_num=0    
    # b.config(state='normal') 
    # resetTurn()   
     
                     
        

     


# function called when the piece is clicked. 
def clicked(event, thispiece, dice_num):
    if dice_num!=0:
        global b
        x,y = thispiece['position']
        if thispiece['turn'] == True:
            if thispiece['inGame'] == False and dice_num==6 :
                x1,y1 = thispiece['startPosition']
                thispiece['inGame']= True           
                board_canvas.coords(thispiece['piece_ID'],x1,y1,x1+50, y1+50)
                # b.config(state='normal')
                resetTurn()    
                return
            elif thispiece['inGame']== False:

                d.config(state='active') 
                return
            elif dice_num==6:
                # hide_overlapping_pieces(thispiece)
                move(x,y,thispiece)
                # resetTurn()
                b.config(state='active')
                return
            elif thispiece['inGame']== True:
                # Hide overlapping pieces for the current turn
                # hide_overlapping_pieces(thispiece)
                move(x,y,thispiece)
                resetTurn()
            # next_button.config(state='normal')
            dice_num=0
            d.config(text=' -',)

       


# lets create oval as a piece
for colour, piece_list in pieces.items():
    for pieceNo, piece in enumerate(piece_list): # pieceNo is the index, piece is the dictionary
        x1,y1= home_positions[colour][pieceNo]  
        x2= x1+cell_size  #coordinates of right bottom vertex
        y2= y1+cell_size
        oval_id = board_canvas.create_oval(x1,y1,x2,y2, fill= colour, outline= 'black', width=2)

        #now we store the ovalid in pieces
        piece['piece_ID'] = oval_id   
        #bind each piece to a button click, #button 1 is left mouse click
        board_canvas.tag_bind(oval_id, '<Button-1>', lambda event, thispiece=piece: clicked(event, thispiece, dice_num))



# start the game

show_launcher()

root.mainloop()