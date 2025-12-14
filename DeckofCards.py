# O'Tria Fee
# CIS261
# Deck of Cards

class Card:
    # Create constructor (__init__) to initialize rank and suit
    # Create string representation method if needed
    def __init__(self, rank, suit):
        self.rank = rank
        self.suit = suit

    def __str__(self):
        return f"{self.rank} of {self.suit}"


class Deck:
    # Create constructor (__init__) to initialize deck property
    # Hint: deck should be a list of Card objects
    # Create method to shuffle the deck
    def __init__(self):
        ranks = ["Ace", "2", "3", "4", "5", "6", "7", "8", "9", "10", "Jack", "Queen", "King"]
        suits = ["Hearts", "Diamonds", "Clubs", "Spades"]
        self.deck = [Card(rank, suit) for rank in ranks for suit in suits]

    def shuffle(self):
        import random
        random.shuffle(self.deck)

    # Create method to deal cards
    def deal(self, num_cards):
        dealt_cards = self.deck[:num_cards]
        self.deck = self.deck[num_cards:]
        return dealt_cards

    # Create method to count remaining cards
    def count_cards(self):
        return len(self.deck)


# Test your Card and Deck classes here
def main():
    # Create a deck
    deck = Deck()

    # Shuffle the deck
    deck.shuffle()

    print("Card Dealer\n")
    print("I have shuffled a deck of 52 cards.\n")

    # Deal some cards
    num = int(input("How many cards would you like ?: "))
    print("\nHere are your cards:\n")

    cards = deck.deal(num)
    for card in cards:
        print(card)

    # Count remaining cards
    print(f"\nThere are {deck.count_cards()} cards left in the deck.\n")
    print("Good luck!")
    input("Press any key to continue")


if __name__ == "__main__":
    main()