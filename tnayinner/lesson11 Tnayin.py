# Black Jack


import random

master = ['♥', '♦', '♣', '♠']
qarter = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
kalod = [i + j for i in master for j in qarter]
print(kalod)

mixed = []
while kalod:
    i = random.randint(0 ,len(kalod) - 1)
    mixed.append(kalod[i])
    kalod.pop(i)
kalod = mixed    



def get_value(hand):
    value = 0
    Tuz = 0
    for card in hand:
        rank = card[1:]
        if rank in ['J','Q','K']:
            value += 10
        elif rank == 'A':
            Tuz += 1   
            value +=11
        else:
            value += int(rank)
    while value > 21 and Tuz:
        value -= 10
        Tuz -= 1
    return value  


player = [kalod.pop(), kalod.pop()]
dealer = [kalod.pop(), kalod.pop()]

print("your cards:", player,"=>", get_value(player))       
print("Dealer cards :",[dealer[0], "??"])


while True:
    your_choice = input("more(h) or stop(s) ? " ).lower()
    if  your_choice == "h":
        player.append(kalod.pop())
        print("You take : ",player[-1])
        print("Your cards :",player,"=>",get_value(player))
        if get_value(player) > 21:
            print("You are loose")
            exit()
    elif your_choice == "s":
        break
    else:
        print("Enter 'h' or 's'.")


print("\nDealer cards :",dealer,"=>", get_value(dealer))
while get_value(dealer) < 17 :
    dealer.append(kalod.pop())
    print("Dealer take:", dealer[-1])
    print("Dealers card :", dealer,"=>", get_value(dealer))



player_score =  get_value(player)
dealer_score = get_value(dealer)


print("\n== results ==")
print("Your card:",player,"=>" ,player_score)
print("Dealer card:",dealer,"=>" ,dealer_score)
if player_score > 21:
    print("You lose 😢")
elif dealer_score > 21:
    print("You won 🎉")
elif player_score > dealer_score:
    print("You won 🎉")
elif player_score < dealer_score:
    print("You lose 😢")
else:
    print("Nobody wins, it's a tie 🤝")    












