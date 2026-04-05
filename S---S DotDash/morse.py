morse_dict = {
    'A': '.-', 'B': '-...', 'C': '-.-.', 'D': '-..',
    'E': '.', 'F': '..-.', 'G': '--.', 'H': '....',
    'I': '..', 'J': '.---', 'K': '-.-', 'L': '.-..',
    'M': '--', 'N': '-.', 'O': '---', 'P': '.--.',
    'Q': '--.-', 'R': '.-.', 'S': '...',
    'T': '-', 'U': '..-', 'V': '...-', 'W': '.--',
    'X': '-..-', 'Y': '-.--', 'Z': '--..',
    ' ': '/', '0': '-----', '1': '.----', '2': '..---',
    '3': '...--', '4': '....-', '5': '.....', '6': '-....',
    '7': '--...', '8': '---..', '9': '----.',
    '!': '-.-.--', '?': '..--..', '.': '.-.-.-', ',': '--..--',
    ':': '---...', ';': '-.-.-.', "'": '.----.', '"': '.-..-.',
    '-': '-....-', '/': '-..-.', '@': '.--.-.',
    '(': '-.--.', ')': '-.--.-', '&': '.-...', '+': '.-.-.',
    '=': '-...-', '_': '..--.-', '$': '...-..-', ' ': '/'

}

# Reverse dictionary
reverse_dict = {
    value: key for key, value in morse_dict.items()
    }

def text_to_morse(text):
    result = ''
    for char in text:
        if char in morse_dict:
            result += morse_dict[char] + ' '
    return result

def morse_to_text(morse):
    result = ''
    words = morse.split(' ')
    for code in words:
        if code in reverse_dict:
            result += reverse_dict[code]
    return result


#  loop for user interaction
while True:
    print("Choose an option:")
    print("1. ABC to Morse")
    print("2. Morse to ABC")
    print("3. Exit")

    choice = input("Enter choice (1/2/3): ")

    if choice == '1':
        text = input("Enter text: ").upper().lower()
        print("Morse Code:", text_to_morse(text))

    elif choice == '2':
        morse = input("Enter Morse Code (space between letters): ")
        print("Text:", morse_to_text(morse))

    elif choice == '3':
        print("Exiting program... ")
        break 

    else:
        print("Invalid choice , try again")