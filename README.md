# Gutenberg Word Counter

A command-line Python tool that downloads books from Project Gutenberg and analyzes word frequency in the text.

The program fetches HTML pages of books, extracts paragraph text, tokenizes words, and computes frequency statistics.

## Features

- download books directly from Project Gutenberg
- extract text from HTML pages
- tokenize and clean words
- compute word frequency statistics
- analyze multiple books from a list of URLs
- count words either *per book* or *across all books combined*
- accept input from *URL list or standard input*

## Requirements

Python 3

## Example usage

Analyze books listed in a file:

python gutenberg_word_counter.py -w books.txt

Display the 20 most frequent words:

python gutenberg_word_counter.py -w books.txt -m20

Analyze each book separately:

python gutenberg_word_counter.py -w books.txt -k

Analyze a single book directly from URL:

python gutenberg_word_counter.py -w https://www.gutenberg.org/files/1342/1342-h/1342-h.html

## Input file

Example books_example.txt file:

https://www.gutenberg.org/files/1342/1342-h/1342-h.htm](https://www.gutenberg.org/cache/epub/2701/pg2701-images.html  
https://www.gutenberg.org/cache/epub/84/pg84-images.html
https://www.gutenberg.org/cache/epub/43/pg43-images.html
https://www.gutenberg.org/cache/epub/2641/pg2641-images.html

## Notes

This project was created as part of a university programming assignment.  
One of the requirements was to manually parse HTML content without using libraries such as BeautifulSoup.

## Author

Małgorzata Matejko-Kurek  
2026


