responses = {
    "hello":"Hi there",
    "bye":"Goodbye",
    "ai":"AI stands for Artificial Intelligence",
    "python":"Python is a programming language",
    "lums":"LUMS (Lahore University of Management Sciences)",
    "thankyou":"Welcome",
    "hi":"Hello",
    "help":"commands available to help you: hello bye ai python lums thankyou hi"
}

while True:
    raw_input= input("You: ")
    clean_input=raw_input.lower().strip()
    if clean_input=="bye":
        print(responses.get(clean_input,"Sorry I cannot comment on this"))
        break
    print(responses.get(clean_input,"Sorry I cannot comment on this"))
    