"""Count the words in Romeo and Juliet and print the most frequent ones."""

import play


def get_words(text):
    """Split text into lowercase words without surrounding punctuation."""
    punctuation = ".,;:!?'\"-()[]´`’‘_"
    words = []
    # Replace dashes with spaces, so split() separates word—word.
    for word in text.replace('—', ' ').split():
        word = word.strip(punctuation)
        # An empty string is falsy, so pure punctuation is skipped.
        if word:
            words.append(word.lower())
    return words


def words_frequency(words):
    """Return a dict that maps each word to how often it occurs."""
    count_word_occurrences = {}
    for word in words:
        if word not in count_word_occurrences:
            count_word_occurrences[word] = 0
        count_word_occurrences[word] += 1
    return count_word_occurrences


def top_n_words(freq, n):
    """Return the n most frequent words as a dict, most frequent first."""
    # Store (occurrence, word) tuples, so sorting orders by occurrence.
    # Swapping keys and values in a dict instead would lose words with
    # the same count, because dict keys are unique.
    words_by_occurrence = []
    for word, occurrence in freq.items():
        words_by_occurrence.append((occurrence, word))
    words_by_occurrence.sort(reverse=True)
    # Dicts keep their insertion order (since Python 3.7), so the
    # ranking survives and printing can happen in main().
    top_n_dict = {}
    for occurrence, word in words_by_occurrence[:n]:
        top_n_dict[word] = occurrence
    return top_n_dict


def print_top_n(top_n_dict):
    """Print one line per word with its rank."""
    rank = 1
    for word, occurrence in top_n_dict.items():
        print(f'Top {rank} is "{word}" with {occurrence} occurrences.')
        rank += 1


def main(text, n=50):
    words = get_words(text)
    freq = words_frequency(words)
    print('Let\'s count all words in Shakespeare\'s "Romeo and Juliet"!')
    n_answer = input(
        f'How many Top Words do you want to know? \n'
        f'(supports 1 - {len(freq)}, invalid input defaults to {n}): ')
    if n_answer.isdigit() and 1 <= int(n_answer) <= len(freq):
        n = int(n_answer)
    top_n_dict = top_n_words(freq, n)
    print_top_n(top_n_dict)


if __name__ == '__main__':
    main(play.PLAY)
