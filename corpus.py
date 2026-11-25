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
