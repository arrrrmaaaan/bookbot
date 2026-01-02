from stats import get_num_words, get_char_count, sort_char_count

def get_book_text(path):
    with open(path) as f:
        file_contents = f.read()
    return file_contents

def main():
    print("============ BOOKBOT ============")

    path_to_file = "books/frankenstein.txt"
    contents = get_book_text(path_to_file)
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
main()