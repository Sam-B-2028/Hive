import pygame
import math
import HiveLogic

pygame.init()

screen_width: int = 1300
screen_height: int = 950
screen = pygame.display.set_mode((screen_width, screen_height))

pygame.display.set_caption("Hive")
clock = pygame.time.Clock()
dt = 0
running = True

screen.fill("white")

sRect_Start_x: int = screen_width/2-150
sRect_Start_y: int = screen_height/2-50

startingRect = pygame.draw.rect(screen,"black",pygame.Rect(sRect_Start_x,sRect_Start_y,300,100))
text = pygame.font.Font(None, size=30).render('click here to start game', True, (255,255,255))
text = screen.blit(text, (screen_width/2-110,screen_height/2))
#last value being 2 shifts the row
game_board = [
             [0,0,0,0,1,0,0,0,0],
             [0,0,0,1,1,0,0,0,2],#shifted row
             [0,0,0,1,1,1,0,0,0],
             [0,0,1,1,1,1,0,0,2],#shifted row
             [0,0,1,1,1,1,1,0,0],
             [0,1,1,1,1,1,1,0,2],#shifted row
             [0,1,1,1,1,1,1,1,0],
             [1,1,1,1,1,1,1,1,2],#shifted row
             [1,1,1,1,1,1,1,1,1],
             [1,1,1,1,1,1,1,1,2],#shifted row
             [0,1,1,1,1,1,1,1,0],
             [0,1,1,1,1,1,1,0,2],#shifted row
             [0,0,1,1,1,1,1,0,0],
             [0,0,1,1,1,1,0,0,2],#shifted row
             [0,0,0,1,1,1,0,0,0],
             [0,0,0,1,1,0,0,0,2],#shifted row
             [0,0,0,0,1,0,0,0,0]
             ]
player: int = 1
p1_starting_pieces = [HiveLogic.queen(1,None),HiveLogic.grasshopper(1,None),HiveLogic.grasshopper(1,None),HiveLogic.ant(1,None),HiveLogic.ant(1,None),HiveLogic.ant(1,None),HiveLogic.beetle(1,None),HiveLogic.beetle(1,None),HiveLogic.spider(1,None),HiveLogic.spider(1,None),HiveLogic.mosquito(1,None),HiveLogic.ladybug(1,None)] #3 = queen, #4 = grasshopper, #5 = ant, #6 = beatle, #7 = spider, #8 = mosiquito, #9 = ladybug
p2_starting_pieces = [HiveLogic.queen(2,None),HiveLogic.grasshopper(2,None),HiveLogic.grasshopper(2,None),HiveLogic.ant(2,None),HiveLogic.ant(2,None),HiveLogic.ant(2,None),HiveLogic.beetle(2,None),HiveLogic.beetle(2,None),HiveLogic.spider(2,None),HiveLogic.spider(2,None),HiveLogic.mosquito(2,None),HiveLogic.ladybug(2,None)]

# Source - https://stackoverflow.com/a/29064375
# Posted by ciechowoj, modified by community. See post 'Timeline' for change history
# Retrieved 2026-05-12, License - CC BY-SA 4.0
def draw_ngon(Surface, color, n, radius, position):
    pi2 = 2 * 3.14

    return pygame.draw.lines(Surface,
          color,
          True,
          [(math.cos(i / n * pi2) * radius + position[0], math.sin(i / n * pi2) * radius + position[1]) for i in range(0, n)])

def createBoard(Surface, radius_of_hex: int, starting: tuple):
    board = game_board
    nextPos: tuple = starting
    rectList = []
    collumn: int = -1
    row: int  = 0
    for i in board:
        if i[8] == 2:
            for j in i:
                collumn+=1
                if j != 0:
                    if j == 1:
                        rectList.append((draw_ngon(Surface,"black",6,radius_of_hex,(nextPos[0],nextPos[1]+(radius_of_hex))),(row,collumn)))
                    elif j == 2:
                        pass
                    else:
                        #todo: figure out how to make on board bugs keep track of team
                        rectList.append((draw_bug(Surface,radius_of_hex,(nextPos[0],nextPos[1]+(radius_of_hex)),j,j.player),(row,collumn)))
                nextPos = (nextPos[0],nextPos[1] + (radius_of_hex*2))
        else:
            for j in i:
                collumn+=1
                if j != 0:
                    if j == 1:
                        rectList.append((draw_ngon(Surface,"black",6,radius_of_hex,nextPos),(row,collumn)))
                    else:
                        rectList.append((draw_bug(Surface,radius_of_hex,nextPos,j,j.player),(row,collumn)))
                    
                nextPos = (nextPos[0],nextPos[1] + (radius_of_hex*2))
        row += 1
        collumn = -1
        nextPos = (nextPos[0] + ((3/4)*radius_of_hex)+radius_of_hex, starting[1])

        #previous rendition that I'm not deleting yet:
        # for j in i:
        #     if j != 0:
        #         if j == 1:
        #             draw_ngon(Surface,"black",6,radius_of_hex,nextPos)
        #         if j == 2:
        #             draw_ngon(Surface,"black",6,radius_of_hex,(nextPos[0],nextPos[1]+(radius_of_hex)))
        #     nextPos = (nextPos[0],nextPos[1] + (radius_of_hex*2))
        # nextPos = (nextPos[0] + ((3/4)*radius_of_hex)+radius_of_hex, starting[1]

    return rectList
def draw_bug(Surface, radius_of_hex: int, placement: tuple,bug_type, team:int):
    #placeholder letters to repersent each bug
    font = pygame.font.Font(None,50)
    if bug_type == 0:
        text = font.render("N",True,"black")
        screen.blit(text,(placement[0],placement[1]))
    if isinstance(bug_type,HiveLogic.queen):
        text = font.render("Q",True,"black")
        screen.blit(text,(placement[0],placement[1]))
    if isinstance(bug_type,HiveLogic.grasshopper):
        text = font.render("G",True,"black")
        screen.blit(text,(placement[0],placement[1]))
    if isinstance(bug_type,HiveLogic.ant):
        text = font.render("A",True,"black")
        screen.blit(text,(placement[0],placement[1]))
    if isinstance(bug_type,HiveLogic.beetle):
        text = font.render("B",True,"black")
        screen.blit(text,(placement[0],placement[1]))
    if isinstance(bug_type,HiveLogic.spider):
        text = font.render("S",True,"black")
        screen.blit(text,(placement[0],placement[1]))
    if isinstance(bug_type,HiveLogic.mosquito):
        text = font.render("M",True,"black")
        screen.blit(text,(placement[0],placement[1]))
    if isinstance(bug_type,HiveLogic.ladybug):
        text = font.render("L",True,"black")
        screen.blit(text,(placement[0],placement[1]))
    if team == 1:
        return draw_ngon(Surface,"red", 6, radius_of_hex,placement)
    if team == 2:
        return draw_ngon(Surface,"blue", 6, radius_of_hex,placement)
def create_starting_tiles(Surface, radius_of_hex: int, p1_starting: tuple, p2_starting:tuple):
    next = p1_starting
    rectList = []
    for i in p1_starting_pieces:
        rectList.append(draw_bug(Surface,radius_of_hex,next,i,1))
        next = (next[0] + (radius_of_hex)+radius_of_hex, next[1])
    next = p2_starting
    for i in p2_starting_pieces:
        rectList.append(draw_bug(Surface,radius_of_hex,next,i,2))
        next = (next[0] + (radius_of_hex)+radius_of_hex, next[1])

    return rectList

def place_bug(bug_type, location:tuple, oldLocation:tuple, player_turn:int, remove: bool):
    if player_turn == 1:
            if bug_type.above != None:
                game_board[oldLocation[0]][oldLocation[1]] = bug_type.above
                bug_type.above = None
            else:
                game_board[oldLocation[0]][oldLocation[1]] = 1
            if game_board[location[0]][location[1]] != 1:
                bug_type.above = game_board[location[0]][location[1]]
            game_board[location[0]][location[1]] = bug_type
            if remove == True:
                p1_starting_pieces.remove(bug_type)

            
    if player_turn == 2:
            if bug_type.above != None:
                game_board[oldLocation[0]][oldLocation[1]] = bug_type.above
                bug_type.above = None
            else:
                game_board[oldLocation[0]][oldLocation[1]] = 1
            if game_board[location[0]][location[1]] != 1:
                bug_type.above = game_board[location[0]][location[1]]
            game_board[location[0]][location[1]] = bug_type
            if remove == True:
                p2_starting_pieces.remove(bug_type)
            
    
boardRectList = []
startingTileRectList = []
selectedBug: int = 1
bugBool: bool = False
board_select: bool = False
old_loc: tuple = (0,0)
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.MOUSEBUTTONDOWN and startingRect.collidepoint(pygame.mouse.get_pos()):
            sRect_Start_x = -500
            startingRect = pygame.draw.rect(screen,"black",pygame.Rect(sRect_Start_x,sRect_Start_y,300,100))
            screen.fill("white")
            boardRectList: list[pygame.Rect] = createBoard(screen, 35,(screen_width/2-475,sRect_Start_y-225))
            startingTileRectList: list[pygame.Rect,tuple] = create_starting_tiles(screen,35,(35,30),(35,screen_height-30))
        for s_tile in startingTileRectList:
            if bugBool == False:
                if event.type == pygame.MOUSEBUTTONDOWN and s_tile.collidepoint(pygame.mouse.get_pos()):
                    bugBool = True
                    pieceLocationTracker: int = 0
                    if player == 1:
                        for piece in p1_starting_pieces:
                            if s_tile.left == pieceLocationTracker:
                                selectedBug = piece
                                board_select = False
                                break
                            else:
                                pieceLocationTracker += 70
                    if player == 2:
                        for piece in p2_starting_pieces:
                            if s_tile.left == pieceLocationTracker:
                                selectedBug = piece
                                board_select = False
                                break
                            else:
                                pieceLocationTracker += 70
        for board_tile in boardRectList:
            if bugBool == True:
                if event.type == pygame.MOUSEBUTTONDOWN and board_tile[0].collidepoint(pygame.mouse.get_pos()):
                        place_bug(selectedBug,board_tile[1],old_loc,player,not board_select)
                        screen.fill("white")
                        createBoard(screen, 35,(screen_width/2-475,sRect_Start_y-225))
                        startingTileRectList = create_starting_tiles(screen,35,(35,30),(35,screen_height-30))
                        bugBool = False
                        if player == 1: player = 2
                        else: player = 1
                        break
            elif bugBool == False:
                    if event.type == pygame.MOUSEBUTTONDOWN and board_tile[0].collidepoint(pygame.mouse.get_pos()):
                        selectedBug = game_board[board_tile[1][0]][board_tile[1][1]]
                        old_loc = (board_tile[1][0],board_tile[1][1])
                        if selectedBug != 0 and selectedBug != 1 and selectedBug != 2:
                            bugBool = True
                            board_select = True
                            break
        
                        
       
    # if event.type == pygame.MOUSEBUTTONDOWN and startingRect.collidepoint(pygame.mouse.get_pos()):
    #     sRect_Start_x = -500
    #     startingRect = pygame.draw.rect(screen,"black",pygame.Rect(sRect_Start_x,sRect_Start_y,300,100))
    #     screen.fill("white")
    #     boardRectList: list[pygame.Rect] = createBoard(screen, 35,(screen_width/2-475,sRect_Start_y-225))
    #     startingTileRectList: list[pygame.Rect,tuple] = create_starting_tiles(screen,35,(35,30),(35,screen_height-30))
    
    # for s_tile in startingTileRectList:
    #     if bugBool == False:
    #         if event.type == pygame.MOUSEBUTTONDOWN and s_tile.collidepoint(pygame.mouse.get_pos()):
    #             bugBool = True
    #             pieceLocationTracker: int = 0
    #             if player == 1:
    #                 for piece in p1_starting_pieces:
    #                     if s_tile.left == pieceLocationTracker:
    #                         selectedBug = piece
    #                         board_select = False
    #                         break
    #                     else:
    #                         pieceLocationTracker += 70
    #             if player == 2:
    #                 for piece in p2_starting_pieces:
    #                     if s_tile.left == pieceLocationTracker:
    #                         selectedBug = piece
    #                         board_select = False
    #                         break
    #                     else:
    #                         pieceLocationTracker += 70

                ##TESTING CODE
                ##print(f"{selectedBug}")
    # for board_tile in boardRectList:
    #         if bugBool == True:
    #             if event.type == pygame.MOUSEBUTTONDOWN and board_tile[0].collidepoint(pygame.mouse.get_pos()):  
    #                     print(f"{board_tile[1]}")
    #                     place_bug(selectedBug,board_tile[1],old_loc,player,not board_select)
    #                     screen.fill("white")
    #                     createBoard(screen, 35,(screen_width/2-475,sRect_Start_y-225))
    #                     startingTileRectList = create_starting_tiles(screen,35,(35,30),(35,screen_height-30))
    #                     bugBool = False
    #                     if player == 1: player = 2
    #                     else: player = 1
    #                     pygame.time.delay(300)
                        
            # elif bugBool == False:
            #     if event.type == pygame.MOUSEBUTTONDOWN and board_tile[0].collidepoint(pygame.mouse.get_pos()):
            #             selectedBug = game_board[board_tile[1][0]][board_tile[1][1]]
            #             old_loc = (board_tile[1][0],board_tile[1][1])
            #             if selectedBug != 0 and selectedBug != 1 and selectedBug != 2:
            #                 bugBool = True
            #                 board_select = True
            #                 print(f"{selectedBug}")
            #                 pygame.time.delay(300)


    pygame.display.flip()
    dt = clock.tick(60) / 10000

pygame.quit()




