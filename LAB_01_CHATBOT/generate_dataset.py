import random

# ---------------- GENERAL CONVERSATION BANK ----------------

conversation_blocks = [
    # Greetings
    [
        ("Hello ?", "Hi there !"),
        ("How are you doing ?", "I’m doing well , thank you ."),
        ("That’s good to hear .", "Yes , it’s been a nice day .")
    ],

    [
        ("Hey !", "Hello !"),
        ("What’s up ?", "Not much , just taking it easy ."),
        ("Sounds relaxing .", "It really is .")
    ],

    # Daily life
    [
        ("How was your day ?", "It was busy but productive ."),
        ("What kept you busy ?", "I had work and some personal tasks ."),
        ("Did you finish everything ?", "Almost , I’ll complete the rest tomorrow .")
    ],

    [
        ("Did you get enough sleep ?", "Not really , I slept late ."),
        ("That’s not good .", "I know , I’ll sleep early tonight .")
    ],

    # College / studies
    [
        ("How are your classes going ?", "They are going fine so far ."),
        ("Which subject is difficult ?", "Operating systems is quite challenging ."),
        ("Are you managing it ?", "Yes , with regular study .")
    ],

    [
        ("Are exams coming soon ?", "Yes , they start next month ."),
        ("Are you prepared ?", "I’m preparing step by step .")
    ],

    # Office / calls
    [
        ("Hello ?", "Good morning , this is the office calling ."),
        ("Why are you calling ?", "I’m calling regarding your appointment ."),
        ("Is it urgent ?", "Not urgent , but important .")
    ],

    [
        ("Can I speak to someone else ?", "Yes , I’ll transfer your call ."),
        ("Thank you .", "You’re welcome .")
    ],

    # Health / emergencies
    [
        ("Have you treated any real emergencies ?",
         "Yes , we worked with paramedics during training ."),
        ("That sounds serious .",
         "It was intense , especially seeing critical injuries ."),
        ("Did it affect you ?", "At first yes , but training helps .")
    ],

    [
        ("Are you feeling okay now ?", "Yes , I’m feeling much better ."),
        ("That’s a relief .", "Thank you for asking .")
    ],

    # Weather / travel
    [
        ("How is the weather today ?", "It’s warm and pleasant ."),
        ("Any rain expected ?", "No , it looks clear today .")
    ],

    [
        ("Have you traveled recently ?", "Yes , I visited a nearby city ."),
        ("Did you enjoy it ?", "Yes , it was refreshing .")
    ],

    # Emotions / feelings
    [
        ("You seem tired .", "Yes , it’s been a long day ."),
        ("You should rest .", "I will , thanks for the advice .")
    ],

    [
        ("Are you feeling stressed ?", "A little , but I’m managing ."),
        ("That’s good .", "Yes , staying calm helps .")
    ],

    # Help / assistance
    [
        ("Can you help me with something ?", "Sure , what do you need ?"),
        ("I need some advice .", "I’ll try my best to help .")
    ],

    [
        ("Do you understand the problem ?", "Yes , I think I do ."),
        ("What should I do ?", "Take it step by step .")
    ],

    # Casual chat
    [
        ("What are you doing now ?", "I’m just chatting with you ."),
        ("Nice .", "Yes , it’s enjoyable .")
    ],

    [
        ("Do you like conversations ?", "Yes , I enjoy meaningful talks ."),
        ("Me too .", "That’s great .")
    ]
]

# ---------------- DATASET GENERATOR ----------------

def generate_dataset(output_file, target_lines=10000):
    lines_written = 0

    with open(output_file, "w", encoding="utf-8") as f:
        while lines_written < target_lines:
            block = random.choice(conversation_blocks)

            for q, a in block:
                f.write(q + "\n")
                f.write(a + "\n\n")
                lines_written += 2

                if lines_written >= target_lines:
                    break

    print(f"✅ Generated approximately {lines_written} lines in {output_file}")


if __name__ == "__main__":
    generate_dataset(
        output_file="chatbot_data.txt",
        target_lines=10000
    )
