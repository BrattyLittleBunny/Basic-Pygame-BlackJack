import pygame
import copy
import random

pygame.init()
#Global Variables
cards = ['2','3','4','5','6','7','8','9','10','J','Q','K','A']
one_deck = 4 * cards
decks = 1

Width = 600
Height = 900
screen = pygame.display.set_mode([Width, Height])
pygame.display.set_caption('Pygame Blackjack!')
fps = 60
timer = pygame.time.Clock()
font = pygame.font.Font('freesansbold.ttf', 44)
smaller_font = pygame.font.Font('freesansbold.ttf', 36)
#win/loss/draw
records = [0,0,0]
player_score = 0
dealer_score = 0
results = ['', 'Player Busted ;~;', 'Player Wins :D', 'Dealer wins', 'Tie game']

#deal cards randomly from deck, make function for 1 at a time
def deal_cards(hand, gd):
    card = random.randint(0,len(gd))
    hand.append(gd[card-1])
    gd.pop(card-1)
    #print(hand, gd)
    return hand, gd

#draw the cards onto screen, one of dealers is hidden
def draw_cards(ph, dh, dreveal):
    for i in range(len(ph)):
        pygame.draw.rect(screen, 'white', [70 + (70 * i), 460 + (5*i), 120, 220], 0, 5)
        screen.blit(font.render(ph[i], True, 'black'), (75+ (70*i), 465 + (5*i)))
        screen.blit(font.render(ph[i], True, 'black'), (75+ (70*i), 635 + (5*i)))
        pygame.draw.rect(screen, 'red', [70 + (70 * i), 460 + (5*i), 120, 220], 5, 5)
    #if player hasn't finished, dealer will hide card
    for i in range(len(dh)):
        pygame.draw.rect(screen, 'white', [70 + (70 * i), 160 + (5*i), 120, 220], 0, 5)
        if i != 0 or dreveal:
            screen.blit(font.render(dh[i], True, 'black'), (75+ (70*i), 165 + (5*i)))
            screen.blit(font.render(dh[i], True, 'black'), (75+ (70*i), 335 + (5*i)))
        else:
            screen.blit(font.render('???', True, 'black'), (75+ (70*i), 165 + (5*i)))
            screen.blit(font.render('???', True, 'black'), (75+ (70*i), 335 + (5*i)))
        pygame.draw.rect(screen, 'blue', [70 + (70 * i), 160 + (5*i), 120, 220], 5, 5)
    
#show what score you have
def calculate_score(hand):
    handscore = 0
    aces_count = hand.count('A')
    for i in range(len(hand)):
        #for 2-9 just add the number
        for j in range(8):
            if hand[i] == cards[j]:
                handscore += int(hand[i])
        #for 10 and faces add 10
        if hand[i] in ['10', 'J', 'Q', 'K']:
            handscore += 10
        #for aces, add 11, if over 21 turn it to 1
        elif hand[i] == 'A':
            handscore += 11
    if handscore > 21 and aces_count > 0:
        for i in range (aces_count):
            if handscore > 21:
                handscore -= 10
    return handscore

#draw scores on screen
def draw_scores(pscore, dscore, reveal):
    screen.blit(font.render(f'Score: [{pscore}]', True, 'white'), (350, 400))
    if reveal:
        screen.blit(font.render(f'Score: [{dscore}]', True, 'white'), (350, 100))
    
#does wins/losses :3 UwU. i like going UwU
def check_endgame(hact, dscore, pscore, out, rec, adds):
    #check endgame scenarios. IE: Player stood, bust, or black jacked
    # result 1: bust, 2 win, 3 loss, 4 draw
    if not hact and dscore >= 17:
        if player_score > 21:
            out = 1
        elif dscore < pscore <= 21 or dscore > 21:
            out = 2
        elif pscore < dscore and dscore <= 21:
            out = 3
        else:
            out = 4
        
        if adds:
            if out == 1 or out == 3:
                rec[1] += 1
            elif out == 2:
                rec[0] += 1
            else:
                rec[2] += 1
        
            adds = False    
    return out, rec, adds


#draw game conditions and buttons :3
def draw_game(act, rec, res):
    button_list = []
    #initially on startup (not active) only option is to deal a hand
    if not act:
        #drawing a button
        deal = pygame.draw.rect(screen, 'white', [150, 20, 300, 100], 0, 5)
        #adds a border to the button
        pygame.draw.rect(screen, 'green', [150, 20, 300, 100], 3, 5)
        deal_text = font.render('Deal Hand', True, 'black')
        screen.blit(deal_text, (165, 50))
        button_list.append(deal)
    #once game starts, show hit and stand buttons, and win/loss record :D
    else:
        hit = pygame.draw.rect(screen, 'white', [0, 700, 300, 100], 0, 5)
        pygame.draw.rect(screen, 'green', [0, 700, 300, 100], 3, 5)
        hit_text = font.render('Hit Me!', True, 'black')
        screen.blit(hit_text, (55, 735))
        button_list.append(hit)
        stand = pygame.draw.rect(screen, 'white', [300, 700, 300, 100], 0, 5)
        pygame.draw.rect(screen, 'green', [300, 700, 300, 100], 3, 5)
        stand_text = font.render('Stand!', True, 'black')
        screen.blit(stand_text, (355, 735))
        button_list.append(stand)
        hist_text = smaller_font.render(f'Wins: {rec[0]}     Loses: {rec[1]}     Draws: {rec[2]}', True, 'white')
        screen.blit(hist_text, (15, 840))
    #if there's an outcome, display a restart button
    if res != 0:
        
        screen.blit(font.render(results[res], True, 'white'), (15, 25))
        deal = pygame.draw.rect(screen, 'white', [150, 220, 300, 100], 0, 5)
        pygame.draw.rect(screen, 'green', [150, 220, 300, 100], 3, 5)
        pygame.draw.rect(screen, 'black', [153, 223, 294, 94], 3, 5)
        deal_text = font.render('New Hand', True, 'black')
        screen.blit(deal_text, (165, 250))
        button_list.append(deal)
    
    return button_list


# main func, i like mine to be in a function to call later. idk why, feels right :3 UwU
def main():
    initial_deal = False
    run = True
    game_deck = copy.deepcopy(decks * one_deck)
    player_hand = []
    dealer_hand = []
    outcome = 0
    active = False
    revealed_dealer = False
    hand_active = False
    add_score = False
    global dealer_score, player_score, records
    #main loop
    while run:
        #run game at framerate and fill screen with bgcolor
        timer.tick(fps)
        screen.fill('black')
        #initial deal to player and dealer
        if initial_deal:
            for i in range(2):
                player_hand, game_deck = deal_cards(player_hand, game_deck)
                dealer_hand, game_deck = deal_cards(dealer_hand, game_deck)
            #print(player_hand, dealer_hand)
            initial_deal = False
        
        #once game activated, calculate scoresdsfasdf and display cards
        if active:
            player_score = calculate_score(player_hand)
            draw_cards(player_hand, dealer_hand, revealed_dealer)
            if revealed_dealer:
                dealer_score = calculate_score(dealer_hand)
                if dealer_score < 17:
                    dealer_hand, game_deck = deal_cards(dealer_hand, game_deck)
            draw_scores(player_score, dealer_score, revealed_dealer)

        buttons = draw_game(active, records, outcome)

        #event handling
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
            if event.type == pygame.MOUSEBUTTONUP:
                if not active:
                    if buttons[0].collidepoint(event.pos):
                        active = True
                        initial_deal = True
                        game_deck = copy.deepcopy(decks * one_deck)
                        player_hand = []
                        dealer_hand = []
                        outcome = 0
                        hand_active = True
                        outcome = 0
                        add_score = True
                        revealed_dealer = False

                else: 
                    if buttons[0].collidepoint(event.pos) and player_score < 21 and hand_active:
                        player_hand, game_deck = deal_cards(player_hand, game_deck)
                    elif buttons[1].collidepoint(event.pos) and not revealed_dealer:
                        revealed_dealer = True
                        hand_active = False
                    elif len(buttons) == 3:
                        if buttons[2].collidepoint(event.pos):
                            active = True
                            initial_deal = True
                            game_deck = copy.deepcopy(decks * one_deck)
                            player_hand = []
                            dealer_hand = []
                            outcome = 0
                            hand_active = True
                            outcome = 0
                            add_score = True
                            dealer_score = 0
                            player_score = 0
                            revealed_dealer = False
        
        if hand_active and player_score >= 21:
            hand_active = False
            revealed_dealer = True
        
        outcome, records, add_score = check_endgame(hand_active, dealer_score, player_score, outcome, records, add_score)

        pygame.display.flip()
    pygame.quit()



if __name__ == "__main__":
    main()
    