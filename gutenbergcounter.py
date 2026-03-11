#!/usr/bin/env python3

import requests
import re
import sys

def read_args():
	"""
	Reads programm arguments. Check options: -w, -m, -k.

	Returns:
		tuple: URLs list, number of top words and per-page output flag.
	"""
	urls = [] # collect URLs
	number = 100 # default number of TOP words
	per_page = False # flag - print results for each URL separately or together. 

	arguments = sys.argv[1:] # all arguments without program name

	# Option "-w": where URLs come from (URLs, file or stdin)
	if "-w" in arguments:
		for arg in arguments:
			# URLs
			if arg.startswith("http"):
				urls.append(arg)
			# File
			elif arg.endswith(".txt"):
				with open(arg, "r") as f:
					for line in f:
						line = line.strip()
						if line:
							urls.append(line)
			# Stdin
			elif arg == "-":
				data = sys.stdin
				for line in data:
					line = line.strip()
					if line:
						urls.append(line)
			# Ignore other arguments starting with"-" - they will be processed later
			elif arg.startswith("-"):
				pass
			# Give error if do not have valid URLs sources
			else:
				print("Arguments error")

	# Option "-m": custom number of TOP words (format -m20)
	for arg in arguments:
		if arg.startswith("-m"):
			number = int(arg[2:])

	# Option "-k": print results for each URL separately
	if "-k" in arguments:
		per_page = True

				
	return urls, number, per_page


def download_page(url):
	"""
	Downloads a website using the URL and return its HTML text.
	"""
	
	html_text = requests.get(url)
	return html_text.text


def get_paragraphs(html):
	"""
	Extracts only the text inside <p>...</p> tags from HTML and return clean text.
	"""

	text = "" # Collect text from paragraphs
	lines = html.split("\n") # split the whole HTML into lines
	paragraph = "" # collect clean lines from one paragraph
	in_paragraph = False # flag - if we are inside <p>...</p>

	for l in lines:
		l = l.strip()
		# start of paragraph
		if "<p>" in l:
			in_paragraph = True
			r = re.search(r"<p>(.*)", l) # Matches the text that appears in a line after the <p> tag
			paragraph = r.group(1)
			continue

		# end of paragraph
		if "</p>" in l:
			r = re.match(r"(.*)</p>", l) # Matches the text that appears in a line before the </p> tag
			paragraph += " " + r.group(1) 
			in_paragraph = False
			if paragraph.strip() != "":
				text += paragraph.strip() + "\n"
				paragraph = ""

		if in_paragraph:
			clean = re.sub(r"<.*?>", "", l).strip() # remove all HTML tags from line
			if clean != "":
				if paragraph == "":
					paragraph = clean
				else:
					paragraph += " " + clean
	return text


def get_words(text):
	"""
	Extracts words from text using English-specific tokenization rules.

	Arguments:
		text (str): Input text.

	Returns:
		list[str]: List of cleaned words.
	"""

	text = re.sub(r"[^a-z-']+", " ", text.lower())
	words = text.split()

	clean_words = [] # List of words excluding standalone "-" or "'", and words starting or ending with those character

	for w in words:
		w = w.strip("-'")
		if w:
			clean_words.append(w)
	words = clean_words

	return words 


def count_words(words):
	"""
	Counts how many times each words appears, skipping common STOP words such as "the", "and", "is" etc.

	Arguments:
		words (list[str]): List of words.

	Returns:
		dict[str:int]: Dictionary with word counts.

	"""

	stop_words = ["the", "a", "an", "and", "or", "but", "is", "are", "was",
	"were", "be", "been", "in", "on", "for", "to", "of", "by", "is", "this", 
	"that", "you", "i", "he", "she", "we", "they", "them", "his", "her", "my",
	"me", "with", "which", "as", "not", "from", "have", "when", "at", "your",
	"him", "so", "one", "all", "could", "will", "if", "had", "it", "their",
	"would", "who", "more", "am", "our", "its", "do", "did", "us", "these",
	"can", "those", "there", "up", "s", "out", "some", "no", "what", "then", "out", "now", 
	"whale", "yet", "such", "any", "ye", "over", "than", "upon", "into", "very", "about",
	"here", "only", "other", "before", "down", "t", "though", "has", "how", "after", "again", 
	"must", "may", "should", "every", "said", "most", "being", "while", "seemed", "own",
	"last", "where", "might", "ever", "thou", "even", "through", "never", "much", "made", 
	"himself", "many", "away", "almost", "throught", "among", "myself", "too", "towards",
	"shall", "thought"]

	words_count = {} # New dictionary word: count
	
	for w in words:
		if w not in stop_words:
			if w not in words_count:
				words_count[w] = 1
			else:
				words_count[w] += 1

	return words_count


def top_words(words_count, number):
	"""
	Takes the words-count dictionary and print the most frequent words in an amount depending on the number input.
	"""

	pairs = list(words_count.items()) # list pairs: word, count
	sorted_pairs = sorted(pairs, key = lambda x: x[1], reverse = True) # Sorting in descending order by word count

	for i in range(number):
		if i >= len(sorted_pairs): # Ensure if number of TOP words to display not exceed the number of keys.
			break
		else:
			print(*sorted_pairs[i]) # unpacked tuples to display


def program():
	"""
	Main program function.

	Reads input arguments, downloads pages, extracts text, counts words and print statistics.
	"""
	urls, number, per_page = read_args()

	# Ensure that exist at least one URL
	if not urls:
		print("no URLs")
		return

	all_text = "" # Collect join text from all books

	# Option not per page: print results for the URLs together.
	if not per_page:
		for url in urls:
			html = download_page(url)
			text = get_paragraphs(html)
			all_text += text + " "

		words = get_words(all_text)
		words_count = count_words(words) 

		print(f"\nTOP {number} words:")
		top_words(words_count, number)

	# Options per page: print results for each URL separately.
	else:
		for url in urls:
			html = download_page(url)
			text = get_paragraphs(html)
			words = get_words(text)
			words_count = count_words(words)
			print(f"\nTOP {number} words from\n{url}")
			top_words(words_count, number)

if __name__ == "__main__":
	program()

