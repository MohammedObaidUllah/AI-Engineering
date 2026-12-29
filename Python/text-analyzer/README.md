# Text Analyzer

A Python command-line tool that cleans a paragraph and reports word counts, frequencies, and word-length statistics.

## Features

- Converts text to lowercase and replaces ASCII punctuation with spaces.
- Counts total and unique words.
- Calculates word frequencies and identifies the most frequent word.
- Calculates average word length to two decimal places.
- Groups words by length, preserving repeated occurrences.
- Rejects empty, whitespace-only, and ASCII punctuation-only input.

## Requirements

- Python 3
- No third-party dependencies (uses the standard library `string` module).

## Usage

Open a terminal in the `text-analyzer` directory and run:

```bash
python main.py
```

## Example

```text
Enter a paragraph: AI is amazing. AI is amazing!
Word Count: 6
Unique Word Count: 3
Word Frequencies: {'ai': 2, 'is': 2, 'amazing': 2}
Most Frequent Word: ai
Average Word Length: 3.67
Group By Length: {2: ['ai', 'is', 'ai', 'is'], 7: ['amazing', 'amazing']}
```

## Implementation

The application separates text normalization, analysis, and command-line interaction into individual functions. Normalization uses a list and `join()` to avoid repeated string concatenation. The frequency dictionary is reused to identify the most frequent word.

Average-case overall time complexity is O(n), with O(n) space, where n is the number of input characters.

## Testing

All seven planned manual test cases passed:

- Normal text
- Repeated words and punctuation
- Mixed capitalization
- Empty and whitespace-only input
- ASCII punctuation-only input
- Single-word input
- Hyphenated words

## Known Limitations

- Unicode punctuation, such as curly quotation marks and em dashes, is not explicitly removed.
- Hyphenated words and contractions are split into separate tokens.
- When multiple words share the highest frequency, the first encountered word is returned.

