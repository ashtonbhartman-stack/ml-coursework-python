import re


def problem1(searchstring):
    """
    Match emails.

    :param searchstring: string
    :return: string
    """
    pattern = r'^[A-Za-z]{1,10}\.[1-7][0-9]{2}[a-zA-Z]*@(vought\.com|godolkin\.edu|fbsa\.gov)$'

    found_match = re.search(pattern, searchstring)

    if found_match:
        return "valid"
    else:
        return "invalid"



def problem2(searchstring):
    """
    Extract author and book.

    :param searchstring: string
    :return: tuple
    """
    author_pattern = r'([A-Z][a-zA-Z]* [A-Z][a-zA-Z]*|[A-Z][a-zA-Z]*)'
    book_pattern = r'([A-Z0-9][a-zA-Z0-9]* [A-Z0-9][a-zA-Z0-9]* [A-Z0-9][a-zA-Z0-9]*|[A-Z0-9][a-zA-Z0-9]* [A-Z0-9][a-zA-Z0-9]*|[A-Z0-9][a-zA-Z0-9]*|books)'

    full_pattern = author_pattern + r' wrote ' + book_pattern

    found_match = re.search(full_pattern, searchstring)

    if found_match:
        author_name = found_match.group(1)
        book_name = found_match.group(2)
        return (author_name, book_name)
    else:
        return ("noauthor", "noname")



def problem3(searchstring):
    find_pattern = r'([A-Z][a-zA-Z]*) (Boy|Girl|boy|girl)'
    def swap_words(match_object):
        name = match_object.group(1)
        gender_word = match_object.group(2)
        
        if gender_word == 'Boy':
            new_word = 'Man'
        elif gender_word == 'boy':
            new_word = 'man'
        elif gender_word == 'Girl':
            new_word = 'Woman'
        elif gender_word == 'girl':
            new_word = 'woman'
        return name + " " + new_word

    new_string = re.sub(find_pattern, swap_words, searchstring)

    if new_string == searchstring:
        return "nomatch"
    else:
        return new_string

if __name__ == '__main__':
    # To test your functions, run: python given_tests.py
    # This will import your hw6.py and test all functions
    print("To test your homework functions, please run: python given_tests.py")
