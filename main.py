def reflection_tree():
    print(" Student Reflection")

    mood = input("What kind of day did you have? (good/bad/neutral): ").lower()

    if mood == "good":
        reason = input("What made your day good? (studies/friends/productive): ").lower()

        if reason == "studies":
            topic = input("What subject did you focus on today? ")
            print("Great! Consistency in studies is powerful ")

        elif reason == "friends":
            print("Nice! Social balance matters ")

        elif reason == "productive":
            print("Love that! You're building discipline ")

        else:
            print("Please choose from given options.")

    elif mood == "bad":
        issue = input("What went wrong? (low focus/stress/distraction): ").lower()

        if issue == "low focus":
            print("Try studying in short sessions (Pomodoro method).")

        elif issue == "stress":
            print("Take breaks and don't overload yourself.")

        elif issue == "distraction":
            distraction = input("What distracted you? (phone/social media/people): ").lower()
            print("Try reducing that distraction tomorrow.")

        else:
            print("Please choose from given options.")

        control = input("Was this in your control? (yes/no): ").lower()

        if control == "yes":
            print("Good—you can improve it tomorrow ")
        elif control == "no":
            print("Some things are out of control. Stay calm.")
        else:
            print("Please answer yes or no.")

    elif mood == "neutral":
        print("An average day is still okay ")
        improve = input("What could have made it better? ")
        print("Nice decision")

    else:
        print("Please choose from given options only.")

    learn = input("What did you learn today (study or life)? ")
    plan = input("What is ONE thing you will do better tomorrow? ")

    print("\n Reflection Complete. You're are learning new things every day")

# Run
reflection_tree()