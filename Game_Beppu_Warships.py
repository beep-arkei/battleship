import os
from enum import Enum
 
def clear_screen():
    os.system('cls')
    

class CellState(Enum):
    EMPTY = 0
    SHIP = 1
    MISS = 2
    HIT = 3
    DOWN = 4
    PLACING = 5
    SHROUDED = 6

def cellStatePrint(cellValue):
    match cellValue:
        case 0:
            return " "
        case 1:
            return "S"
        case 2:
            return "X"
        case 3:
            return "O"
        case 4:
            return "█"
        case 5:
            return "+"
        case 6:
            return "#"
        case _:
            return "?"
        
class Orientation(Enum):
    NORTH = 0
    EAST = 1
    SOUTH = 2
    WEST = 3

class Side(Enum):
    LEFT = 0
    RIGHT = 1
    
class GamePhase(Enum):
    PREGAME = 0
    SETUP = 1
    INGAME = 2
    ENDGAME = 3

class Field:
    def __init__(self, y_length, x_width, players):
        self.fieldLength = y_length
        self.playerWidth = x_width
        self.fieldWidth = 2 * x_width
        self.fieldArray = [[CellState.EMPTY]]
        self.players = players
        
        for i in range(self.fieldWidth):
            self.fieldArray[0].append(CellState.EMPTY)
        tempRow = self.fieldArray[0]
        for i in range(self.fieldLength):
            self.fieldArray.append(tempRow)
        
    def printField(self):
        
        separator = "     |:+:|     " #separator between fields
        
        #Printing Player Names
        tag = ["[A] ", #might modify tag system
               "[B] "]
        print(f"{tag[0]}{self.players[0]}", end="")
        for _ in range(int(self.fieldWidth*3/2) - len(self.players[0]) + len(separator) - len(tag[0])):
            print(" ", end="")
        print(f"{tag[1]}{self.players[1]}")
        
        #Printing X coordinates
        for i in range(1, int(self.playerWidth+1)):
            print(f" {i} " if i < 10 else f" {i}", end="")
        for _ in range(len(separator)):
            print(" ", end="")
        for i in range(1, int(self.playerWidth+1)):
            print(f" {i} " if i < 10 else f" {i}", end="")
        print("")
        
        #Printing Main Two Fields
        for i in range(self.fieldLength):
            for j in range(self.fieldWidth+1):
                if j == self.fieldWidth/2:
                    print(separator, end="")        
                else:
                    print(f"[{cellStatePrint(self.fieldArray[i][j].value)}]", end="")
            print("\n", end="")
        
class ShipCount:
    def __init__(self, shipCount):
        self.ship1 = shipCount[0]
        self.ship2 = shipCount[1]
        self.ship3 = shipCount[2]
        self.ship4 = shipCount[3]
    def __str__(self):
        return f"[s1={self.ship1}, s2={self.ship2}, s3={self.ship3}, s4={self.ship4}]"
    
class Player:
    def __init__(self, name, shipCount, side, alive):
        self.name = name
        self.shipCount = ShipCount(shipCount)
        self.side = side
        self.alive = alive
    def __str__(self):
        return f"Player {self.name} with ship count {self.shipCount} on the {self.side} - {self.alive}"


    
class Ship:
    def __init__(self, length, team, position, orientation):
        self.length = length
        self.team = team
        self.position = position
        self.orientation = orientation
    
def printBanner():
    print("╔════════════════════════════╗")
    print("║  BEPPUSHIPS - Terminal War ║")
    print("╚════════════════════════════╝")

def askInputs(players, length, width, shipCount):
    
    print("Enter the Following Information:")
    players[0] = input("\tName of Player A: ")
    players[1] = input("\tName of Player B: ")
    
    choice = input("Use Default Game Values? (y/n): ").lower()
    if choice == "y":
        length = 10
        width = 10
        shipCount[:] = [3,3,2,1]
    else: 
        print("Enter the Following Game Values: ")
        length = int(input("\tBattlefield Length (y): "))
        width = int(input("\tBattlefield Width (x): "))
        print("\tNumber of Ships with the Following Sizes:")
        for i in range(4):
            shipCount[i] = int(input(f"\t\tLength {i+1}: "))
            
    return players, length, width, shipCount
        
    
    


clear_screen()
# length = 10
# width = 10
# players = ["Pompeii Balatero",
#         "Marvin Jansol"]
# shipCount = [3,
#             3,
#             2,
#             1]

#Game Values Declaration
run = True
length = None
width = None
players = [None,
        None]
shipCount = [None, #1
            None, #2
            None, #3
            None] #4

while(run):
    clear_screen()
    
    printBanner()
    players, length, width, shipCount = askInputs(players, length, width, shipCount)
    
    playingField = Field(length, width, players)
    playerA = Player(players[0], shipCount, Side.LEFT.name, True)
    playerB = Player(players[1], shipCount, Side.RIGHT.name, True)

    clear_screen()
    printBanner()
    playingField.printField()

    print(playerA)
    print(playerB)
    
    input("\nPress Enter to exit...")




