import random

class Card:
    def __init__(self, suit, rank):
        self.suit = suit
        self.rank = rank

    def __str__(self):
        return f"{self.rank['rank']} of {self.suit}"


class Deck:
    def __init__(self):
        self.cards = []
        suits = ["spades", "clubs", "hearts", "diamonds"]

        ranks = [
            {"rank": "A", "value": 11},
            {"rank": "2", "value": 2},
            {"rank": "3", "value": 3},
            {"rank": "4", "value": 4},
            {"rank": "5", "value": 5},
            {"rank": "6", "value": 6},
            {"rank": "7", "value": 7},
            {"rank": "8", "value": 8},
            {"rank": "9", "value": 9},
            {"rank": "10", "value": 10},
            {"rank": "J", "value": 10},
            {"rank": "Q", "value": 10},
            {"rank": "K", "value": 10},
        ]

        for suit in suits:
            for rank in ranks:
                self.cards.append(Card(suit, rank))

    def shuffle(self):
        random.shuffle(self.cards)

    def deal(self, number):
        return [self.cards.pop() for _ in range(number) if self.cards]


class Hand:
    def __init__(self, dealer=False):
        self.cards = []
        self.dealer = dealer
        self.value = 0

    def add_card(self, cards):
        self.cards.extend(cards)

    def calculate_value(self):
        self.value = 0
        aces = 0

        for card in self.cards:
            self.value += card.rank["value"]
            if card.rank["rank"] == "A":
                aces += 1

        while self.value > 21 and aces:
            self.value -= 10
            aces -= 1

    def get_value(self):
        self.calculate_value()
        return self.value

    def is_blackjack(self):
        return self.get_value() == 21

    def display(self, show_all_dealer_cards=False):
        print(f"{'Dealer' if self.dealer else 'Your'} Hand:")
        for i, card in enumerate(self.cards):
            if self.dealer and i == 0 and not show_all_dealer_cards:
                print("Hidden")
            else:
                print(card)

        if not self.dealer:
            print("Value:", self.get_value())
        print()


class Game:
    def play(self):
        games_to_play = int(input("How many games do you want to play? "))

        for game_number in range(1, games_to_play + 1):
            deck = Deck()
            deck.shuffle()

            player_hand = Hand()
            dealer_hand = Hand(dealer=True)

            for _ in range(2):
                player_hand.add_card(deck.deal(1))
                dealer_hand.add_card(deck.deal(1))

            print("*" * 30)
            print(f"Game {game_number}")
            print("*" * 30)

            player_hand.display()
            dealer_hand.display()

            if self.check_winner(player_hand, dealer_hand):
                continue

            choice = ""
            while player_hand.get_value() < 21 and choice not in ["s", "stand"]:
                choice = input("Hit or Stand? (h/s): ").lower()
                if choice in ["h", "hit"]:
                    player_hand.add_card(deck.deal(1))
                    player_hand.display()

            if self.check_winner(player_hand, dealer_hand):
                continue

            while dealer_hand.get_value() < 17:
                dealer_hand.add_card(deck.deal(1))

            dealer_hand.display(show_all_dealer_cards=True)

            self.check_winner(player_hand, dealer_hand, True)

        print("Thanks for playing!")


    def check_winner(self, player_hand, dealer_hand, game_over=False):
        if not game_over:
            if player_hand.get_value() > 21:
                dealer_hand.display(show_all_dealer_cards=True)
                print(f"player total: {player_hand.get_value()}")
                print(f"Dealer total: {dealer_hand.get_value()}")
                print("You busted. Dealer wins!")
                return True

            elif dealer_hand.get_value() > 21:
                dealer_hand.display(show_all_dealer_cards=True)
                print(f"player total: {player_hand.get_value()}")
                print(f"Dealer total: {dealer_hand.get_value()}")
                print("Dealer busted. You win!")
                return True

            elif player_hand.is_blackjack() and dealer_hand.is_blackjack():
                dealer_hand.display(show_all_dealer_cards=True)
                print(f"player total: {player_hand.get_value()}")
                print(f"Dealer total: {dealer_hand.get_value()}")
                print("Both players have blackjack! Tie!")
                return True

            elif player_hand.is_blackjack():
                dealer_hand.display(show_all_dealer_cards=True)
                print(f"player total: {player_hand.get_value()}")
                print(f"Dealer total: {dealer_hand.get_value()}")
                print("You have blackjack. You win!")
                return True

            elif dealer_hand.is_blackjack():
                dealer_hand.display(show_all_dealer_cards=True)
                print(f"player total: {player_hand.get_value()}")
                print(f"Dealer total: {dealer_hand.get_value()}")
                print("Dealer has blackjack. Dealer wins!")
                return True

        else:
            dealer_hand.display(show_all_dealer_cards=True)
            print(f"player total: {player_hand.get_value()}")
            print(f"Dealer total: {dealer_hand.get_value()}")

            if player_hand.get_value() > dealer_hand.get_value():
                print("You win!")
            elif player_hand.get_value() == dealer_hand.get_value():
                print("Tie!")
            else:
                print("Dealer wins.")
            return True

        return False

Game().play()
