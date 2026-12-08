import os
import urllib.request

if not os.path.exists('brown_corpus.txt'):
    raw_bytes = urllib.request.urlopen(
      'http://www.sls.hawaii.edu/bley-vroman/brown.txt')
    brown_corpus = raw_bytes.read().decode('utf8').replace('\r\n', '\n')
    with open('brown_corpus.txt', 'w', encoding = 'utf-8') as out:
        out.write(brown_corpus)
else:
    with open('brown_corpus.txt', 'r', encoding = 'utf-8') as inp:
        brown_corpus = inp.read()
brown_250 = brown_corpus[:250]

from tokeniser import Tokenise
from tokeniser import get_stats

tokeniser = Tokeniser()
#print(tokeniser.tokenise_on_punctuation(brown_250))
tokeniser.train(brown_corpus)
#print(repr(tokeniser.tokenise(brown_250)))
#print(repr(tokeniser.tokenise(brown_250, use_unk = True)))
#print(repr(tokeniser.tokenise("Budget : l’effort demandé aux départements sera réduit «très significativement», annonce Michel Barnier", use_unk=True)))
#print(repr(tokeniser.tokenise_with_count_threshold(brown_250, 1000)))
#print(repr(tokeniser.tokenise_with_count_threshold(brown_250, 1000, use_unk=True)))
#print(repr(tokeniser.tokenise_with_freq_threshold(brown_250, 0.00001)))
#print(repr(tokeniser.tokenise_with_freq_threshold(brown_250, 0.00001, use_unk = True)))


raw_bytes_austen = urllib.request.urlopen(
    'https://www.gutenberg.org/cache/epub/1342/pg1342.txt')
pride_and_prejudice = raw_bytes_austen.read().decode('utf-8').replace('\r\n', '\n').replace('\ufeff', '')

pride_and_prejudice_tokenised = tokeniser.tokenise_with_count_threshold(pride_and_prejudice, 5)

brown_tokenised = tokeniser.tokenise_with_count_threshold(brown_250, 1000)
print(get_stats(brown_tokenised))
