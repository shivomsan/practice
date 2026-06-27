text = input("Enter the Sentence and the word : ")

def is_palindrome_standard(text):
    # Normalize: remove non-alphanumeric and convert to lowercase
    cleaned = ''.join(char.lower() for char in text if char.isalnum())
    # Compare string to its reverse
    return cleaned == cleaned[::-1]

# def is_palindrome(text: str):
#     # Use walrus operator to clean the text in-place within the condition
#     # This filters out non-alphanumeric chars and lowercases the string
#     if (cleaned := ''.join(char.lower() for char in text if char.isalnum())) == cleaned[::-1]:
#         return True
#     return False
print(is_palindrome_standard(text))