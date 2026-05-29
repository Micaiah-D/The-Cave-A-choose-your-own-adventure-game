#Allows for more responses in choose your own adventure
positive_responses = ["Yes", "Yeah", "Sure", "Yep", "Y"]
negative_responses = ["No", "Nah", "Nope", "N"]



print("You walk into a deep dark cave.")
#Make a more extensive choose your own adventure game and see where it leads and how deep you can make it. 
print("There is a torch hanging off the wall. You pick it up.") 
print("As you walk down you reach a floor. There are two doors.")
print("The left door has the words 'SAFE' hanging ominously above it.")   
print("The right one has 'DANGER' etched in a weird substance above that one.")

# First option and all the routes down the three paths. 

print("Which route do you take?")
print("Left, Right, or turn back...")
print("***Choose Left, or Right to proceed***")

roomChoice = input("> ")

if (roomChoice == "left"):
        print("You decide to go down the left corridor.")
        print("There is a dripping noise coming from this path.")
        print("There is a knife on the ground and you pick it up.")
        print("'WHO GOES THERE' you hear a voice shout...")
        print("***Do you answer it?***")
        print("***TYPE 'Y' FOR YES OR 'N' FOR NO***")
    
responseChoice = input("> ")

if (responseChoice == "Y"):
        print("'Hello! It has been a long time since I've spoken to someone...'")
        print("'Show yourself' they say....")
        print("You walk into the light of the room and are met with a gigantic spider woman.")
        print("She looks down at you with a smile on her face.")
        print("BIG SPIDER: It has been quite some time since I've last spoken to anyone. Nice to meet you.")
        print("You timidly respond.")
        print("BIG SPIDER: I'm thankful for your response. Though I know I can be scary, I simply want to just talk to someone.")
        print("BIG SPIDER: The last person ran off when they saw my appearance.")
        print("BIG SPIDER: Sit down. Rest. Let's discuss things.")
        print("*****Time passes...*****")
        print("Thank you for taking to time to get to know me.")
        print("***Would you like this reward or nothing at all?***")
        print("***TYPE 'reward' OR 'decline'***")

    #REWARD OR NOTHING ROUTE
escapeChoice = input("> ")

if (escapeChoice == "reward"):
        print("Here. Take the reward.")
        print("You notice its a scribbled piece of paper.")
        print("You look back at her and she smiles at you.")
        print("You leave the cave and walk towards the exit")
        print("When you make it outside the cave, you look back one last time and glance at the paper.")
        print("In blood its a number to call her!!!")
        print("Do you decide to throw it away or keep it?")
        print("***PRESS 'Y' FOR YES OR 'N' FOR NO***")


keepChoice = input("> ")

if (keepChoice == "Y"):
        print("You keep it and smile back at the entrance of the cave.")
        print("This could be the start of a new romance...")
        print("Thank you for playing...")
        
    

elif (keepChoice == "N"):
        print("You hear noise come from behind you quickly!")
        print("You pull out your knife ready for combat—")
        print("BIG SPIDER: HOW DARE YOU REJECT ME!")
        print("Is the last thing you hear before you're eaten whole!")
        print("Thank you for playing.")
        

elif (escapeChoice == "decline"):
        print("BIG SPIDER: Well. Nice talking to you.")
        print("As you turn to walk away you feel something tap your butt.")
        print("You glare at her with suspicion but leave.")
        print("When you make it outside you start to feel something crackling in your pocket.")
        print("You pull it out and see a scribbled up paper")
        print("It reads...")
        print("For not coming on too strong and accepting the reward for bare minimum conversation.")
        print("I offer you my scent. So that wherever you go. I will know. And I will be there to watch over you.")
        print("There's a kiss at the bottom of the paper...")
        print("You run home and sell your house, making sure she doesn't make due on her promise.")
        print("Thank you for playing!")
        

elif (responseChoice == "N"):
        print("You try to sneak back the way you came.")
        print("Something hits you on the head and you pass out.")
        print("*****TIME PASSES*****")
        print("When you wake up, there is a spider monster and she looks angry at you.")
        print("She's got you upside down.")
        print("BIG SPIDER: I just wanted to talk as it's been forever! How dare you!")
        print("BIG SPIDER: I'm going to let you down, seeing as I am an amicable individual.")
        print("***She lets you down***")
        print("BIG SPIDER: Now. Can we talk?")
        print("***DO YOU TALK WITH HER?***")

#To talk or not to talk.
talkChoice = input("> ")

if (talkChoice == 'Y'):
        print("BIG SPIDER: Well thank you. But seeing as you've already done this once. I don't see why I would talk to someone like you.")
        print("The last thing you see before she eats you is her beady eyes baring down on you...")
        print("Thank you for playing.")
       

elif (talkChoice == 'N'):
        print("She is taken aback by your blasphemy!")
        print("You remember the knife on your person...")
        print("***DO YOU USE IT?***")

knifeChoice = input("> ")

if (knifeChoice == 'Y'):
        print("You cut yourself down with the knife and go in for the assault.")
        print("She's still taken aback so you get the jump on her and cut her down.")
        print("Killing her where she stands...")
        print("BIG SPIDER: Why....")
        print("She dies.")
        print("Behind her body, you see a hole.")
        print("You look through it and find a ton of treasure and something that looks especially precious.")
        print("It's a diary from the looks of it.")
        print("***DO YOU READ THROUGH IT?***")
        print("***Type 'Y' for Yes or 'N' for No.***")

journalChoice = input("> ")

if (journalChoice == "Y"):
        print("You look through it and see all of her inner feelings. All her insecurities. Hopes. Dreams.")
        print("You close it back after hours of reading.")
        print("You look at her frail body in the corner and feel horrible about yourself.")
        print("You take some of her treasure and leave the rest as a memorium of sorts for her.")
        print("When you leave the cave it starts to rain...")
        print("What have you done? you think to yourself.")
        print("Thank you for playing.")
        

elif (journalChoice == "N"):
        print("You decide its better to let sleeping dogs lie...")
        print("You turn to leave but before you do, you accidentally slip on the knife you picked up earlier and die.")
        print("Thank you for playing.")
        


elif (knifeChoice == 'N'):
        print("She notices your weak attempt at trying to escape.")
        print("BIG SPIDER: All you humans. So alike. Making the same choices.")
        print("BIG SPIDER: But it always leads to the same path...")
        print("She looks at you with pity.")
        print("BIG SPIDER: Leave...")
        print("BIG SPIDER: If this is what I cause people to do...It's not worth trying to get to know them.")
        print("She crawls and balls herself into the corner.")
        print("***DO YOU SEE WHATS THE MATTER?***")
        print("***Type 'Y' for Yes or 'N' for No.***")

questionChoice = input("> ")

if (questionChoice == 'Y'):
        print("You ask her what's the matter...")
        print("She shoots acid at you, melting your face off and you die.")
        print("Thank you for playing.")
        

elif (questionChoice == 'N'):
        print("You walk away, looking back one more time.")
        print("You hear a soft whimper as you leave the cave.")
        print("Maybe you could have learned something about each other...")
        print("Thank you for playing.")
        
        





    #2ND OPTION - RIGHT and the routes down this path.
elif (roomChoice == "right"):
        print("You decide to trod down the right path.")
        print("There is a large hole that you leap over.")
        print("Up ahead you hear the sound of digging...")
        print("***DO YOU TURN BACK?***")

forwardChoice = input("> ")

if (forwardChoice == 'Y'):
        print("You see tons of tiny gophers.")
        print("They don't seem to noitce you...")
        print("You walk ahead of them and you fall into a hole.")
        print("You fall in front of a spider, she's massive and she's...")
        print("smiling at you?")
        print("BIG SPIDER: Hello there")
        print("***DO YOU RESPOND OR ATTACK?***")
        print("***TYPE 'talk' OR 'attack'")

greetingRoute = input("> ")

if (greetingRoute == 'talk'):
        print("You get to know her.")
        print("You learn a lot about her")
        print("You laugh about some of the same interests you have.")
        print("Both of you talk so long that hours have passed. You get up to leave")
        print("BIG SPIDER: It was nice meeting you")
        print("BIG SPIDER: Would you like some of my treasure?")
        print("***DO YOU ACCEPT OR DECLINE***")
        print("***TYPE 'accept' OR 'decline' TO PROCEED***")

rewardChoice = input("> ")

if (rewardChoice == "accept"):
        print("You get her number and she smiles at you.")
        print("Suddenly you feel the ground shaking beneath you...")
        print("Below you, the ground gives way and tons of gophers appear! They lift you up and carry you away!")
        print("Too much is happening but you feel something moving in your back pocket.")
        print("When you go down the corridor to the opening once again you notice you're now coming out the left door!")
        print("?????")
        print("You get tossed on the outside of the cave as the gophers rumble back into the cave. There's a glint of webs coming off of them.")
        print("You notice that one of the gophers ayes are hollowed out.")
        print("You feel something in your back pocket.")
        print("You pull it out and its a number and a kiss on the bottom of the paper...")
        print("You're thinking now that this may have been a setup...")
        print("Thank you for playing.")
        

elif (rewardChoice == "decline"):
        print("BIG SPIDER: H-how DARE you decline this divin offering!")
        print("She jumps at you, ingesting you whole!")
        print("Thank you for playing.")
        

if (greetingRoute == 'attack'):
        print("You notice a stray blade on the ground to your left. You pick it up and lunge at her!")
        print("She dodges the attack and hisses at you. Behind her you see an entrance. You fight her to get her to get away from the hole.")
        print("You leap through the hole and see a giant journal in the crack")
        print("There's a torch on the inside and you pick it up, hovering it over the journal. She won't kill you if you have some sort of bargaining chip.")
        print("BIG SPIDER: DON'T DO THAT!")
        print("***DO YOU BURN IT OR NOT***")
        print("***PRESS 'burn' OR 'dont'***")

burnChoice = input("> ")

if (burnChoice == "burn"):
        print("She cries and falls away, watching in horror at what you've done.")
        print("As she weeps you dodge past her and run back the way you came.")
        print("When you reach the entrance to the door you realize you're actually leaving the left door.")
        print("?????")
        print("From the darkness you hear a bunch of pittering noises as the gophers leap at you in attack.")
        print("You fight your way free of them, but notice a large amount of web hovering over them.")
        print("An even louder noise comes running from inside the darkness towards you!")
        print("You narrowly escape and hear her screaming at you to come back")
        print("You trip and run into the night, never looking back.")
        print("In the back of your mind though, you feel bad for what you did to her journal...")
        print("Thank you for playing.")
        

elif (burnChoice == 'dont'):
        print("She thanks you for not doing that.")
        print("BIG SPIDER: I'm not going to hurt you.")
        print("You tiptoe out and she looks relieved")
        print("BIG SPIDER: That was...kind of badass...")
        print("***She blushes at you***")
        print("You sit down and feel tired from the whole ordeal.")
        print("You actaully get to know each other...")
        print("You discover that her name is Aranita")
        print("She lets you go...")
        print("Aranita: Would you like my number?")
        print("***DO YOU ACCEPT OR REJECT HER ADAVANCE?***")
        print("***TYPE 'accept' OR 'decline'?***")

acceptordeclineChoice = input("> ")

if (acceptordeclineChoice == 'accept'):
        print("You get her number and you feel romance sparking...")
        print("Thank you for playing.")
        

elif (acceptordeclineChoice == 'decline'):
        print("BIG SPIDER: No. That...that makes sense...I understand why you'd reject me.")
        print("BIG SPIDER: Have a nice life.")
        print("The gophers appear from behind you and carry you out of the dungeon.")
        print("You look back and notice you're coming out of the left door???")
        print("You realize all roads led to her...")
        print("You're glad you made it out alive.")
        print("Ever since then you've felt something watching you from the corner at night. Or in the darkness...")
        print("Maybe it's her...you're not too sure though...")
        print("Thank you for playing.")
        
        

elif (forwardChoice == 'N'):
        print("You turn back, but feel the ground below you give in!")
        print("***EVERYTHING GOES BLACK***")
        print("When you awake you see a monstrous spider looking down at you.")
        print("BIG SPIDER: How dare you turn your back on me!")
        print("She jumps on top of you, eating you whole.")
        print("Thank you for playing.")
        
