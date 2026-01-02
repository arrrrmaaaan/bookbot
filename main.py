from stats import get_num_words, get_char_count, sort_char_count
import sys

def get_book_text(path):
    with open(path) as f:
        file_contents = f.read()
    return file_contents

def main(path):
    print("============ BOOKBOT ============")

    contents = get_book_text(path)
    print ("Analyzing book found at books/frankenstein.txt...")

    print ("----------- Word Count ----------")
    num_words = get_num_words(contents)
    print(f"Found {num_words} total words")

    char_dictionary = get_char_count(contents)
    # print(char_count)

    print ("----------- Character Count ----------")
    sorted_dict = sort_char_count(char_dictionary)
    for item in sorted_dict:
        print(f"{item['char']}: {item['num']}")

    print ("============= END ===============")

## Run the program

if (len(sys.argv) == 2):
    path = sys.argv[1]
    main(path)
else:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)