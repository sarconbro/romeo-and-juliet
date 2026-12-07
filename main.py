import play


def get_words(text):
    punctuation = ".,;:!?'\"-()[]´`"  # satzzeichen definieren
    words = []  # leere liste init
    for word in text.split():  # loops durch die splits
        word = word.strip(punctuation)  # word ohne satzzeichen am rand
        if word:  # falls word ein leerer string ist == False, wird dann nicht appended
            words.append(word.lower())  # word.lower ohne punctuation in words liste dazu packen
    return words


def words_frequency(words):
    count_word_occurences = {}  # leeres dict init
    for word in words:  # loops durch jedes wort
        if word not in count_word_occurences:  # neuer key anlegen wenn wort 1. mal
            count_word_occurences[word] = 0  # counter für neuen key init = 0
        count_word_occurences[word] += 1  # increment counter für wort
    return count_word_occurences


def top_n_words(freq, n):
    words_by_occurence = []  # leere liste init
    for word, occurence in freq.items():  # loops through freq um:
        words_by_occurence.append((occurence,
                                   word))  # liste zu füllen, aber keys und values swapped (dict hat unique keys, bei swap würden sonst gleiche occurrences (values) verloren gehen)
    words_by_occurence.sort(reverse=True)  # liste sortieren, descending order durch reverse = True
    top_n_dict = {}  # dict init, dict behält order seit python 3.7 - ich möchte nicht die liste als f-string in der func print, sondern in main aufrufen
    for occurence, word in words_by_occurence[:n]:  # loop through liste bis slice n um top n nacheinander zu print
        top_n_dict[word] = occurence  # dict fill für n
    return top_n_dict


def print_top_n(top_n_dict):
    rank = 1  # rank init 1 für f-string
    for word, occurence in top_n_dict.items():  # gibt jedem key/value (word/occurence) pair eine eigene zeile bei output
        print(f'Top {rank} is "{word}" with {occurence} occurences.')
        rank += 1


def main(text, n=50):  # default top 50 output laut aufgabenstellung
    words = get_words(text)
    freq = words_frequency(words)
    print('Let´s count all words in Shakespeare´s "Romeo and Juliet"!')
    n_answer = input(
        f'How many Top Words do you want to know? \n(supports 1 - {len(freq)}, invalid input defaults to 50): ')
    if n_answer.isdigit() and 1 <= int(n_answer) <= len(freq):
        n = int(n_answer)
    top_n_dict = top_n_words(freq, n)
    print_top_n(top_n_dict)


if __name__ == '__main__':
  main(play.PLAY, 10)