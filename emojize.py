import emoji

prompt = input("Input: ").split()

print("Output: ", end="")
for item in prompt:
    if ":" in item:
        print(f"{emoji.emojize(item, language='alias')}", end=" ")
    else:
        print(f"{emoji.emojize(item)}", end=" ")

print()
