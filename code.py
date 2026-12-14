
print("Hello! I am the college helper. Type bye to stop.")

while True:
    question = input("You: ").lower()

    if question == "bye":
        print("Bot: Goodbye!")
        break

    elif "hi" in question or "hello" in question:
        print("Bot: Hello! Welcome to College Helper.")

    elif "library" in question and "fine" not in question:
        print("Bot: The library is open 8:30 am to 6:00 pm, Monday to Saturday.")

    elif "fine" in question:
        print("Bot: A late book costs 2 rupees per day.")

    elif "attendance" in question:
        print("Bot: Students need at least 75 percent attendance in each subject.")

    elif "bus" in question:
        print("Bot: Apply at the transport office with your fee receipt and one photo. A new pass takes three working days.")

    elif "hostel" in question:
        print("Bot: Hostel gates close at 8:30 pm. Weekend visitors can meet students from 4 pm to 6 pm.")

    elif "exam" in question or "hall ticket" in question:
        print("Bot: Download your hall ticket from the student portal one week before exams.")

    elif "bonafide" in question:
        print("Bot: Request a bonafide certificate at the college office. It takes two working days.")

    elif "scholarship" in question:
        print("Bot: Apply through the college office before the deadline.")

    elif "placement" in question:
        print("Bot: The placement cell provides aptitude, communication and technical training.")

    else:
        print("Bot: I do not know. Please contact the office.")
