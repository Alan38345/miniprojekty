def main():
    continuation = True
    while continuation:
        with open("todo.txt", "r") as file:
            zadania = file.read().splitlines()
            print("zadania:")
            for i,z in enumerate(zadania, start=2):
                print(f"{i}.{z}")
        command = input("what you want to do if you dont know the commands click ?")
        lowcommand = command.lower()
        if lowcommand == "add":
            x = how_many_lines()
            addition(x)
        if lowcommand == "?":
            question()
        if lowcommand == "remove":
            x = how_many_lines()
            remove(x)



def addition(count):
    with open("todo.txt", "a") as file:
        for x in range(count):
            question = input()
            file.write(question + "\n")




def question():
    print("""
             The command are:
             "add" for adding the action to the list
             "remove" for removing the action from the list
             "uncheck" to uncheck action in the list
    """)



def remove(count):
    with (open("todo.txt", "r") as file):
        zadania= file.read().splitlines()
    print("""Rewrite the words that you want to remove""")
    for x in range(count):
        removed = input()
        list.remove(removed)
    with open("todo.txt", "w") as file:
        for z in list:
            file.write(z + "\n")



def how_many_lines():
    HowMany = int(input("How many lines you want to add or remove?"))
    return HowMany
main()

