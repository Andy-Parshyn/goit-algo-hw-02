from collections import deque

def palindrome(text) -> bool:
    clean_text = ' '.join(char.lower() for char in text.strip() if char.isalpha() )
    deq = deque(clean_text)
    while len(deq)>1:
        if deq.popleft() != deq.pop():
            return False
    return True
