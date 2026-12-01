class Player:
    def __init__(self, fname, age, credits):
        self.fname= fname
        self.age= age
        self.credits= credits
    def add_credits(self, new_credits):
        self.credits+= new_credits
    def substract_credits(self, bet_credits):
        self.credits-= bet_credits

import random
class Blackjack:
    def __init__(self, player):
        self.player= player
        self.player_hand=[]
        self.dealer_hand=[]
        self.deck= [('A','♥️'), (2,'♥️'), (3,'♥️'), (4,'♥️'), (5,'♥️'), (6,'♥️'), (7,'♥️'), (8,'♥️'), (9,'♥️'), (10,'♥️'), ('J','♥️'), ('Q','♥️'), ('K','♥️'), ('A','♦️'), (2,'♦️'), (3,'♦️'), (4,'♦️'), (5,'♦️'), (6,'♦️'), (7,'♦️'), (8,'♦️'), (9,'♦️'), (10,'♦️'), ('J','♦️'), ('Q','♦️'), ('K','♦️'), ('A','♠️'), (2,'♠️'), (3,'♠️'), (4,'♠️'), (5,'♠️'), (6,'♠️'), (7,'♠️'), (8,'♠️'), (9,'♠️'), (10,'♠️'), ('J','♠️'), ('Q','♠️'), ('K','♠️'), ('A','♣️'), (2,'♣️'), (3,'♣️'), (4,'♣️'), (5,'♣️'), (6,'♣️'), (7,'♣️'), (8,'♣️'), (9,'♣️'), (10,'♣️'), ('J','♣️'), ('Q','♣️'), ('K','♣️')]
        while True:
            self.bet = int(input("How many credits would you like to bet? "))
            if 0 < self.bet <= self.player.credits:
                break
            print("Enter a valid bet")
        self.player.substract_credits(self.bet)
        random.shuffle(self.deck)
        for x in range(2):
            card=self.deck.pop()
            self.player_hand.append(card)
        card = self.deck.pop()
        self.dealer_hand.append(card)
        print("Player cards:")
        for card in self.player_hand:
            print(card[0], card[1])
        print("Dealer cards:")
        for card in self.dealer_hand:
            print(card[0], card[1])
    def card_value(self, hand):
        total=0
        aces=0
        for card in hand:
            rank = card[0]
            if rank in ['J', 'Q', 'K']:
                value= 10
            elif rank == 'A':
                value=11
                aces+=1
            else:
                value= rank
            total+=value
        while total > 21 and aces > 0:
            total -= 10
            aces -= 1
        return total
    def player_turn(self):
        playerpoints= self.card_value(self.player_hand)
        if playerpoints ==21:
            print("Blackjack!")
        else:
            while playerpoints<21:
                player_action= input("Do you want to hit, stay or double? ")
                if player_action.lower() == 'hit':
                    card= self.deck.pop()
                    self.player_hand.append(card)
                    print('Your new card:')
                    print(card[0],card[1])
                    playerpoints=self.card_value(self.player_hand)
                elif player_action.lower()== "stay":
                    playerpoints=self.card_value(self.player_hand)
                    break
                elif player_action.lower()== "double":
                    if self.player.credits >= self.bet:
                        card=self.deck.pop()
                        self.player_hand.append(card)
                        print(card[0],card[1])
                        playerpoints=self.card_value(self.player_hand)
                        self.player.substract_credits(self.bet)
                        self.bet *= 2
                        break
                    else:
                        print("You don't have enough credits")
    def dealer_turn(self):
        playerpoints= self.card_value(self.player_hand)
        dealerpoints=self.card_value(self.dealer_hand)
        if playerpoints>21:
            print("You lost")
            print("Your balance is now:", self.player.credits, "credits")
            input("Press enter to play again: ")
            game=Blackjack(self.player)
            game.player_turn()
            game.dealer_turn()
        else:
            while dealerpoints <= 16:
                card=self.deck.pop()
                self.dealer_hand.append(card)
                dealerpoints = self.card_value(self.dealer_hand)
                print("Dealer's new card:")
                print(card[0],card[1])
                if dealerpoints<=16:
                    input("Press enter to check his next card: ")
            if dealerpoints>21:
                self.player.add_credits((2.5 if playerpoints == 21 and len(self.player_hand) == 2 else 2) * self.bet)
                print("Congratulations, you won!")
                print("Your balance is now:", self.player.credits, "credits")
                input('Press enter to play again: ')
                game=Blackjack(self.player)
                game.player_turn()
                game.dealer_turn()
            elif playerpoints > dealerpoints:
                self.player.add_credits((2.5 if playerpoints == 21 and len(self.player_hand) == 2 else 2) * self.bet)
                print("Congratulations, you won!")
                print("Your balance is now:", self.player.credits, "credits")
                input("Press enter to play again: ")
                game=Blackjack(self.player)
                game.player_turn()
                game.dealer_turn()
            elif playerpoints < dealerpoints:
                print("You lost")
                print("Your balance is now:", self.player.credits , "credits")
                input("Press enter to play again: ")
                game=Blackjack(self.player)
                game.player_turn()
                game.dealer_turn()
            elif dealerpoints == playerpoints:
                self.player.add_credits(self.bet)
                print("There is a tie")
                print("Your balance is now:", self.player.credits, "credits")
            menu = input('Press enter to play again or type menu to selct another game or type exit to quit: ')
            if menu.lower() == 'menu':
                games()
            elif menu.lower() == 'exit':
                exit()
            else:
                game=Blackjack(self.player)
class Slot_machine:
     def __init__(self, player):
        self.player = player
        self.simbols = ['🍉', '🍉', '🍉', '🍉',  '🍒', '🍒', '🍒', '🍒', '🍇', '🍇', '🍇', '🍇',  '🍋', '🍋', '🍋', '🍋',  '💰', '💰', '💰']
        self.trail_1 = []
        self.trail_2 = []
        self.trail_3 = []
        while True:
            self.bet = int(input("How many credits would you like to bet? "))
            if 0 < self.bet <= self.player.credits:
                break
            print("Enter a valid bet")
        self.player.substract_credits(self.bet)
        self.trail_1 = random.choice(self.simbols)
        self.trail_2= random.choice(self.simbols)
        self.trail_3= random.choice(self.simbols)
        print(f"{self.trail_1}     {self.trail_2}     {self.trail_3}")
        if self.trail_1 == self.trail_2:
            if self.trail_1 == self.trail_3:
                print('You won!!!')
                if self.trail_3 == '💰':
                    self.player.add_credits(3*self.bet)
                else:
                    self.player.add_credits(2*self.bet)
            else:
                print('You lost')
        else:
            print('You lost')
        menu = input('Press enter to play again or type menu to selct another game or type exit to quit: ')
        if menu.lower() == 'menu':
            games()
        elif menu.lower() == 'exit':
            exit()
        else:
            game=Slot_machine(self.player)
class Roulette:
        def __init__(self, player):
            self.player = player
            self.numbers = [00, 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36]
            self.red = [1,3,5,7,9,12,14,16,18,19,21,23,25,27,30,32,34,36]
            self.black = [2,4,6,8,10,11,13,15,17,20,22,24,26,28,29,31,33,35]
            self.even = [2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 26, 28, 30, 32, 34, 36]
            self.odd = [1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 21, 23, 25, 27, 29, 31, 33, 35]
            self.fcolumn = [3,6,9,12,15,18,21,24,27,30,33,36]
            self.scolumn = [2,5,8,11,14,17,20,23,26,29,32,35]
            self.tcolumn = [1,4,7,10,13,16,19,22,25,28,31,34]
            self.first_half = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18]
            self.second_half = [19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36]
            self.f12 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
            self.s12 = [13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24]
            self.t12 = [25, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36]
            self.spin = []
            while True:
                self.bet = int(input("How many credits would you like to bet? "))
                if 0 < self.bet <= self.player.credits:
                    break
                print("Enter a valid bet")
            self.player.substract_credits(self.bet) 
            print('============================================================================================================')
            print('|               🟢00                                                      🟢0              |')
            print('|      🔴3   ⚫6   🔴9   🔴12   ⚫15   🔴18   🔴21   ⚫24   🔴27   🔴30   ⚫33   🔴36      | FIRST COLUMN ')
            print('|      ⚫2   🔴5   ⚫8   ⚫11   🔴14   ⚫17   ⚫20   🔴23   ⚫26   ⚫29   🔴32   ⚫35      | SECOND COLUMN')
            print('|      🔴1   ⚫4   🔴7   ⚫10   ⚫13   🔴16   🔴19   ⚫22   🔴25   ⚫28   ⚫31   🔴34      | THIRD COLUMN')
            print('|    [       FIRST 12        ]   [       SECOND 12        ]    [       THIRD 12        ]   |')
            print('|     [ 1 to 18 ]    [ EVEN ]     [ RED 🔴]   [ BLACK ⚫]       [ ODD ]    [ 19 TO 36 ]    |')
            print('============================================================================================================')
            choise = input('Select your number or option for your bet: ')
            self.spin = random.choice(self.numbers)
            print(self.spin)
            if choise.lower() == 'first column':
                if self.spin in self.fcolumn:
                    print('You won!!!')
                    self.player.add_credits(3*self.bet)
                else: 
                    print('You lost')
            elif choise.lower() == 'second column':
                if self.spin in self.scolumn:
                    print('You won!!!')
                    self.player.add_credits(3*self.bet)
                else: 
                    print('You lost')
            elif choise.lower() == 'third column':
                if self.spin in self.tcolumn:
                    print('You won!!!')
                    self.player.add_credits(3*self.bet)
                else: 
                    print('You lost')
            elif choise.lower() == 'red':
                if self.spin in self.red:
                    print('You won!!!')
                    self.player.add_credits(2*self.bet)
                else: 
                    print('You lost')
            elif choise.lower() == 'black':
                if self.spin in self.black:
                    print('You won!!!')
                    self.player.add_credits(2*self.bet)
                else: 
                    print('You lost')
            elif choise.lower() == 'even':
                if self.spin in self.even:
                    print('You won!!!')
                    self.player.add_credits(2*self.bet)
                else: 
                    print('You lost')
            elif choise.lower() == 'odd':
                if self.spin in self.odd:
                    print('You won!!!')
                    self.player.add_credits(2*self.bet)
                else: 
                    print('You lost')
            elif choise.lower() == '1 to 18':
                if self.spin in self.first_half:
                    print('You won!!!')
                    self.player.add_credits(2*self.bet)
                else: 
                    print('You lost')
            elif choise.lower() == '19 to 36':
                if self.spin in self.second_half:
                    print('You won!!!')
                    self.player.add_credits(2*self.bet)
                else: 
                    print('You lost')
            elif choise.lower() == 'first 12':
                if self.spin in self.f12:
                    print('You won!!!')
                    self.player.add_credits(3*self.bet)
                else: 
                    print('You lost')
            elif choise.lower() == 'second 12':
                if self.spin in self.s12:
                    print('You won!!!')
                    self.player.add_credits(3*self.bet)
                else: 
                    print('You lost')
            elif choise.lower() == 'third 12':
                if self.spin in self.t12:
                    print('You won!!!')
                    self.player.add_credits(3*self.bet)
                else: 
                    print('You lost')
            else:
                if choise == self.spin:
                    print('You won!!!')
                    if self.spin == 0:
                        self.player.add_credits(7*self.bet)
                    elif self.spin == 00:
                        self.player.add_credits(7*self.bet)
                    else:
                        self.player.add_credits(5*self.bet)
                else: 
                    print('You lost') 
            print("Your balance is now:", self.player.credits, "credits")
            menu = input('Press enter to play again or type menu to selct another game or type exit to quit: ')
            if menu.lower() == 'menu':
                games()
            elif menu.lower() == 'exit':
                exit()
            else:
                game=Roulette(self.player)

def games():
    while True:
            print('|                🍇                         💰                            ♠️                  |')
            print('|                                                                                            |', end='\r')
            game_selected = input('|                          Which game do you want to play today? ')
            print('|    ♣️                   🎰                       🍒                         ♦️               |')
            print('==============================================================================================')
            if game_selected.lower() == "blackjack":
                credits=int(input('\nHow many credits would you like to start with? '))
                player1=Player(fname,age,credits)
                game=Blackjack(player1)
                game.player_turn()
                game.dealer_turn()
                break
            elif game_selected.lower() == "slot_machine":
                credits=int(input('\nHow many credits would you like to start with? '))
                player1=Player(fname,age,credits)
                game=Slot_machine(player1)
                break
            elif game_selected.lower() == "roulette":
                credits=int(input('\nHow many credits would you like to start with? '))
                player1=Player(fname,age,credits)
                game=Roulette(player1)
                break
            else:
                print("Invalid option. Try again\n")


print('==============================================================================================')
print('|                         🎰                       ♠️                              💰         |')
print('|         🍉               Hello, Welcome to Online casino MiniGames!    🍉           🍒     |')
print('|                  ♦️                            ♥️                            💰              |')
print('|  ♠️    We have a huge variety of games, such as Blackjack, Roulette and Slot Machine  ♦️     |')
print('|                🍋                          ♣️                            🍇                 |')
print('|                                                                                            |', end='\r')
fname = input('|                                   Enter your first name: ')
print('|     🍒                           🎰                             🍋                  ♥️      |')
print('|                                                                                            |', end='\r')
age = int(input('|                                      Enter your age: '))
if age >=21:
    games()
else:
    print('==============================================================================================')
    print("\nSorry, you are under 21, you can not play.")
