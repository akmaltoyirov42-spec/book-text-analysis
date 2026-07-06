# book text analysis

a fun little text-analysis project in python. i took the full text of **Alice's Adventures in Wonderland** (public domain, free from Project Gutenberg) and turned the whole book into stats and charts — most common words, character mentions, sentence length, and a word cloud.

it was a nice way to practice working with text, regex and `Counter`, and honestly it's just cool to see an entire book as data.

## word cloud

![word cloud](images/wordcloud.png)

## most common words

'alice' wins easily — it's her book after all:

![top words](images/top_words.png)

## character mentions

![characters](images/characters.png)

## what i found

- the book is ~27,000 words but only ~2,500 **unique** ones
- **alice** is the single most common word (399 times)
- after Alice, the **Queen** and **King** get mentioned most; the Cheshire Cat and Caterpillar are memorable but actually rare
- the average sentence is ~17 words — fairly long, it's an old book

## the best part

the same code works on **any** book from [Project Gutenberg](https://www.gutenberg.org) — just point it at a different text file and you get instant stats. i used Alice but you could do Sherlock Holmes, Dracula, whatever.

## run it

```bash
git clone https://github.com/akmaltoyirov42-spec/book-text-analysis.git
cd book-text-analysis
pip install -r requirements.txt

python data/download.py       # grabs the Alice text from Project Gutenberg
jupyter notebook analysis.ipynb
```

## what's next

- basic sentiment: is chapter 1 happier than the ending?
- track when each character appears across the book (mentions per chapter)
- compare two books side by side (vocabulary richness, sentence length)
