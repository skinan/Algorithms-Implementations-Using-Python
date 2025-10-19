def is_palindrome(text: str) -> bool:
    """
    Check if a given string is a palindrome.
    
    A palindrome is a string that reads the same forward and backward.
    Example: "racecar", "level", "madam"

    """
    left, right = 0, len(text) - 1
    while left < right:
        if text[left] != text[right]:
            return False
        left += 1
        right -= 1
    return True

# Usage
if __name__ == "__main__":
    word = input('Input a word: ')
    print(f"{word} -> {is_palindrome(word)}")

