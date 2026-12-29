# Romeo and Juliet – Word Count

Counts all words in Shakespeare's *Romeo and Juliet* and prints the most
frequent ones. Built during my training at MSIT (Master School Institute of Technology).

## Beyond the original task

The task asked for the top 50 words of the play, split with `split()` and
printed as `word: count`. This version adds:

- Punctuation is stripped and all words are lowercased, so `Romeo,` and
  `romeo` count as the same word (including typographic apostrophes and
  dashes used in the text).
- You choose how many top words to show; invalid input falls back to 50.
- Counting and printing are separate functions (`top_n_words` returns a
  dict, `print_top_n` prints it).

## Files

- `main.py` – splits the text into words, counts them and prints the top words
- `play.py` – the full text of the play as the constant `PLAY`

## Run

Requires [uv](https://docs.astral.sh/uv/), which also installs the right Python version.

```bash
uv run main.py
```

The program asks how many top words to show.
