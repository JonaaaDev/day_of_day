from os import system as sys
from os import name
from time import sleep
from random import randint as rand


class Player:
    
    def __init__(self):
        self.__live = 5
        self.__score = 0
        self.defeat = False
        
        self.__record = 0
        self.new_record = False
        
    def show_log_record(self):
        print(f"Score {self.__record} new record!!")
        sleep(3)
            
        
    def show_log_party(self):
        print(f"the total live: {self.__live}")
        print(f"the score: {self.__score}")
        
        
    def win(self):
        
        self.__score += 1

    def lost(self):
        
        self.__live -= 1
        if self.__live <= 0:
            self.defeat = True
                   
    def replay(self):
        self.__live = 5
        self.__score = 0
        self.defeat = False
        
        
    def get_record(self):
        print(f"Your best is {self.__record}")     
        sleep(2)
        
    def set_record(self):
        
        if self.__record < self.__score:
            self.__record = self.__score
            self.new_record = True
            return True
            
        else:
            self.new_record = False            
            
        
def clear():
    sys("cls" if name == "nt" else "clear")


def random_num():
    num1 = rand(1,10)
    num2 = rand(1,10)
    return num1, num2, num1 * num2
    

def game(player):
    
    while not player.defeat:
        clear()
    
        player.show_log_party()
        
        
        num1, num2, res = random_num()
    
        try:
            user = int(input(f"{num1} × {num2} = "))
        
        except ValueError as e:
            print(e)
            sleep(1)
            continue
    
        if user == res:
            print("Is correct!")
            player.win()
        else:
            print(f"The result is {res}")
            player.lost()
    
        sleep(1)
        
    if player.set_record():
        player.show_log_record()
        
    sleep(1)            
    
def main():
  
    player = Player()
    
    while True:
        clear()
      
        action = input("Write your command: ")
        
        if action == "play":
            player.replay()
            game(player)
            
        if action == "show":    
            player.get_record()
    
        if action == "exit":
            break

if __name__ == "__main__":
    main()
