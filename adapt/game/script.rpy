# The script of the game goes in this file.

# Declare characters used by this game. The color argument colorizes the
# name of the character.

define b = Character("Brianna", colour = "#c8ffc8")
define t = Character("Mr Freeman", colour ="#cbc8ff")
define l = Character("Lina", colour= "#ffc8d4")
define p = Character("Miss Patel", colour="#ffdbbb")

image bri = im.Scale("bri.png", 1024, 1024) #Enter specific numbers <--
image bri concern= im.Scale("bri concern.png", 1024, 1024) #Enter specific numbers <--
image bri happy= im.Scale("bri happy.png", 1024, 1024) #Enter specific numbers <--

image teach = im.Scale("teach.png", 1024, 1024) #Enter specific numbers <--
image teach angry= im.Scale("teach angry.png", 1024, 1024) #Enter specific numbers <--
image teach proud= im.Scale("teach proud.png", 1024, 1024) #Enter specific numbers <--

image pat = im.Scale("pat.png", 1024, 1024) #Enter specific numbers <--
image pat hurt= im.Scale("pat hurt.png", 1024, 1024) #Enter specific numbers <--
image pat proud= im.Scale("pat proud.png", 1024, 1024) #Enter specific numbers <--


# The game starts here.

label start:

    # Show a background. This uses a placeholder by default, but you can
    # add a file (named either "bg room.png" or "bg room.jpg") to the
    # images directory to show it.

    scene bg classroom with dissolve:
        zoom 1.875

    # This shows a character sprite. A placeholder is used, but you can
    # replace it by adding a file named "eileen happy.png" to the images
    # directory.

    show bri

    # These display lines of dialogue.
    "You wake up and the only thing you remember is your name, Evie. ALSO pretend to remember your dream"
    b "Umm, hello?"

    b "You kinda spaced out there... Are you feeling ok?"
    menu:
        "Yes. Why?":
            jump questionOnBoard
        "No, I don't remember what happened":
            jump explainBest

label explainBest:
    show bri concern
    b "Look at me. I am your bestfriend. And you are Evie."
    b "Its almost like the dream you told me about. Do you remember which dream I am talking about."
    menu:
        "Obviously yes! It was my dream in the end":
            jump questionOnBoard
        "Noo... could you explain?":
            jump lost

label questionOnBoard:
    b "Oh good! Lesson is about to start"
    hide bri 
    "You look ahead, and find unsolvable maths questions staring back"
    scene bg question:
        zoom 1.875
    show teach
    "You look at the teacher and  see his lanyard saying Mr Freeman"
    t "Good to see the chatter has died down... Now lets focus on the starter on the board"
    t "Oh Evie! Smart as ever! Please tell us the answer"
    menu:
        "Is it 4?":
            jump answered
        "I haven't worked it out":
            jump workOut
        "Ummm, I don't know the answer sir":
            show teach scary
            jump lost

label workOut:
    t "I see, you should work it out next time"
    hide teach
    b "Thats a close one"
    b "Hurry up before he gets angry"
    menu:
        "Is it 4?":
            jump answered
        "I can't be asked":
            jump lost

label answered:
    scene bg classroom with dissolve:
        zoom 1.875
    hide teach
    show teach at left
    hide bri
    show bri at right
    t "Ah I am proud of you, just like I expected"
    show bri happy at right
    t "I will leave you guys to it"
    hide teach
    "You let out a sigh after that drilling maths question."
    b "Knew you wouldn't embarrass me"
    hide bri
    "You feel a poke on your shoulder"
    l "Shhhh, don't turn around. I have a question"
    l "So you really don't remember your dream?"
    menu:
        "What dream?":
            l "Keep you card close to your chest"
            jump fake
        "Which one?":
            l "Appear less fake"
            jump fake
        "Nah I remember":
            l "Really now."
            jump fake
        "I dream a lot, which dream?":
            l "The real Evie won't say that."
            jump fake

label fake:
    l "Don't slip up like this again."
    l "Next time someone asks you about your dream, say you remember it"
    l "At least pretend to act like Evie, if you slip up, then something bad will happen"
    "You decide to investigate who is giving advice. You turn around suddenly trying to catch them from shock"
    scene bg wall:
        zoom 1.875
    "You see no one was behind you."
    scene bg classroom with dissolve:
        zoom 1.875
    show bri happy
    b "Who were you talking to?"
    menu:
        "Lina":
            l "rat me out?"
            jump lost
        "Oh myself":
            b "Oh yeah, I forgot how often you do that!"
            jump endMaths
        "No one.     Must have been the wind":
            b "The wind hahaha, you are in a fun mood after solving that maths question"
            jump endMaths

label endMaths:
    t"SHHHH, QUIET DOWN GUYS"
    hide bri
    show teach
    t "Remember the thing that is happening at lunch"
    "You consider asking Brianna about what will happen at lunch but decide against it, following Lina's tips"
    t "CLASS DISMISSED"
    hide teach
    show bri
    b "Lets go"
    "You sit still, still thinking about lunch"
    b "Lets go?"
    "You stand up and enter the hallway"
    scene bg hallway with dissolve:
        zoom 1.875
    "People around you greet you!"
    "You turn to ask Brianna why they all know you, but Lina's warning echoes in your mind"
    b "Hurry up slow coach, only one more lesson till lunch!"
    l "You have Economics"
    "You turn around frantically trying to put a face to Lina but faces blur past as Brianna tugs you along to your seat"
    b "Hey by the way do you remember your dream?"
    menu:
        "Yea!":
            jump econLesson
        "Yea, faintly":
            b "hmmmm"
            jump econLesson
        "Not really":
            jump lost
        "Nope":
            jump lost

label econLesson:
    scene bg classroom with dissolve:
        zoom 1.875
    show pat at right
    p "So everyone get out your econ  textbooks and turn to page 28"
    b "You do have your book right?"
    "You check your bag and find: a lunch box, pencil case, notebook, textbook, laptop, what do you choose?"
    menu:
        "Lunch Box":
            "Ok big back"
            jump lost
        "Pencil case":
            "Useful"
            jump Textbook
        "Notebook":
            jump Textbook
        "Textbook":
            jump gotTextbook
        "Laptop":
            "Why though?"
            jump lost

label Textbook:
    show bri concern
    b "Are you not going to take out your textbook?"
    menu:
        "Yea, let me take out my Textbook":
            jump gotTextbook
        "I think I forgot it at home":
            b "The real Evie won't do that"
            jump lost
        "What are you going to do about it?":
            b "What would I not do is a better question."
            jump lost
        "Nahh I am fine":
            b "We can share mine"
            jump shareTextbook

label gotTextbook:
    "You flip to page 28 and see that your page is different to the people around you"
    "You consider asking why your page is different, but you remember the warning. Do you make an excuse and share with the Brianna or use your own book?"
    menu:
        "Hey Brianna, my book seems outdated, could i share with you?":
            jump shareTextbook
        "You use your book and try to peek at Brianna's book":
            b "You we can share..."
            menu:
                "Could we share?":
                    jump shareTextbook
                "Nah I am fine":
                    p "You can't be in my lesson if you can't see the textbook"
                    jump loser
        "You don't mind not having a book and proceed":
            p "You can't be in my lesson if you can't see the textbook"
            jump loser

label shareTextbook:
    hide bri concern
    hide pat
    scene textBook with dissolve:
        zoom 1.875
    "You notice doodles around the page and random highlights."
    "Random words are highlighted, you try to read them in order."
    "L.I.N.A. You. Won't. be. able. to. see. her. She. Is. everywhere."
    l "Don't lose your attention in lessons."
    "You turn your attention towards the teacher, but realise she has left the classroom."
    "You consider asking Brianna about Lina, do you?"
    menu:
        "Do you know a Lina?":
            jump infoLina
        "You decide against it, remembering Lina's warning":
            jump readTextbook

label infoLina:
    b "Funny you mention her, yes I do"
    b "Do you want to know about her?"
    menu:
        "Yeah, I don't know much about her":
            b "She was your sister, you liar"
            jump lost
        "Its fine, i was just testing you!":
            b "You silly goose"
            jump readTextbook
        "Yea it feels like she is everywhere":
            show bri happy
            b "She was only your twin, its ok to feel that way"
            jump readTextbook

label readTextbook:
    hide bri 
    "You hear a loud crash and look up"
    scene bg classroom with dissolve:
        zoom 1.875
    show pat at left
    "You see Mr Freeman enter the classroom"
    show teach angry at right
    t "HOW. DARE. YOU."
    p "i am so sorry, i didn't mean it, i am so sorry."
    l "Yeah. She better be."
    t "I will see you at lunch"
    "You see Mr Freeman pick up a chair"
    b "TURN AROUND EVIE, PUT YOUR HEAD DOWN"
    hide teach
    hide pat
    scene bg head:
        zoom 1.875
    b "Stay that way until I tell you."
    "You hear a loud thud, curiosity gets you"
    menu:
        "Look up":
            b "NOOO PUT YOUR HEAD DOWN!"
            jump lost
        "Keep your head down":
            jump endEcon
label endEcon:
    "You hear the door open and slam shut."
    p "class, dismissed."
    b "You can open your eyes now!"
    scene bg classroom with dissolve:
        zoom 1.875
    b "Lets go to lunch"
    show bri concern
    "You remember Lina's warning"
    l "GO, move yourself"
    scene bg hall with dissolve:
        zoom 1.875
    "Brianna holds your hand and guides you to a hall and the both of you sit down."
    hide bri concern
    jump lunch

label lunch:
    show teach at left
    show pat hurt at right
    t "Most of you already know what this assembly is about."
    p "It's about Lina"
    l "I told them not to"
    "You turn around to try find her"
    l "Look in a mirror"
    scene bg mirror with dissolve:
        zoom 1.875
    l "This is what I looked like"
    "You think, why is she talking in past tense and then you try to remember but feel a headache"
    l "We were coming back from our trip"
    t "And it was snowing quite heavily"
    l "We had an argument"
    p "And the parents, us, were arguing as well"
    "You feel Brianna's hand on your leg"
    l "We didn't realise"
    t "A cat was crossing the road"
    p "I swerved the car as fast as I could"
    t "But the side of the car... banged hard into the lampost."
    l "And you lost me"
    scene bg street with dissolve:
        zoom 1.875
    "You try very hard and remember slight bit of that night."
    "You consider between finding out why your parents were arguing and leaving the situaton be"
    menu:
        "Continue to find out why parents were arguing":
            jump office
        "Leave the situation be":
            jump won

label office:
    b "I think you should talk this out with your parents."
    hide bri
    p "Follow us to our office"
    hide pat 
    hide teach
    scene bg hallway with dissolve:
        zoom 1.875
    "People around you greet you and shout your name"
    l "Notice how they weren't nice and just pitied you"
    scene bg office with dissolve:
        zoom 1.875
    show teach at right
    show pat at left
    p "We were... always ... suspecting-"
    t "Whats your question. You looked like you had a question."
    p "But shouldn't we justify ourselves first?"
    t "Quiet. Let her talk."
    "You consider your question"
    menu:
        "What were you two arguing about that night?":
            jump explain
        "I forgot":
            l "You should have asked a question"
            jump loser
        "Why don't I remember much?":
            jump forget

label explain:
    p "See, we should have explained from the start."
    t "So your mother and I have been having disagreements. We don't have the same interests."
    p "We were agruing about one our diferent interests and it got heated"
    "You ask about the economics lesson"
    t "Hahahahaha, you see, that was a silly test, to check if you remembered your own parents! Don't worry, it was just make up"
    p "See, it came of when we came in here"
    "You ask why you cannot remember much"
    jump forget

label forget:
    p "The accident was quite strong as it injured both you and your twin heavily"
    t "You lost your memories and so your mum and I decided to check if you had truly recovered your memories"
    p "And turns out you lost your memories but were quite good at masking it!"
    "WELLDONE"
    jump won

label lost:
    scene bg lost:
        zoom 1.875
    "You lost"
    return

    # This ends the game.

label won:
    scene bg won
    "YOU WON!!! HURRAH"
    return
    #ends the game ;)