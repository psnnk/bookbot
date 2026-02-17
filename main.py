from stats import count_words, count_characters, sorted_list
import sys

def get_book_text(filepath):
    with open(filepath) as file:
        return file.read()
    
def main():
    if len(sys.argv) < 2:
        print("Usage: python3 main.py <path_to_book>")
        sys.exit(1)
    book_path = sys.argv[1]
    book_text = get_book_text(book_path)
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {book_path}...")
    word_count = count_words(book_text)
    print("----------- Word Count ----------")
    print(f'Found {word_count} total words')
    char_count = count_characters(book_text)
    #print(char_count)
    sorted_char_count = sorted_list(char_count)
    print("------- Character Count ---------")
    for item in sorted_char_count:
        if item['char'].isalpha():
            print(f"{item['char']}: {item['num']}")
    print("============= END ===============")

main()