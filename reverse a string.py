text = input("Enter the text  :")

def reverse_string(text):
    cleaned = ''.join(char.lower() for char in text if char.isalnum)
    return cleaned[::-1] 

print(reverse_string(text))