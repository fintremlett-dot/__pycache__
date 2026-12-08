import math

class Tokeniser:
    '''A class for tokenising text into individual tokens.'''
    def __init__(self):
        self.punctuation = ['!', '"', '#', '%', '&', "'", '(', ')', '*',
                            ',', '-', '.', '/', ':', ';', '?', '@', '[',
                            ']', '\\', '_', '{', '}', '¡', '§', '«', 
                            '¶', '·', '»', '¿', '‘', '’', '“', '”', '–—'] # list of possible punctuation characters
        self.vocab = []
        self.trained = False

    def tokenise_on_punctuation(self, text):
        tokens = [] #list of all tokens
        current_token = [] #stores characters of the current word

        for char in text:
            if char.isspace() or char in self.punctuation or char == '\n' or char == '\t':
                if current_token:
                    tokens.append(''.join(current_token))
                    current_token = []
            else:
                current_token.append(char)
        if current_token:
            tokens.append(''.join(current_token))
        return tokens

    def train(self, text):
        '''Tokenise the input text and append it to a vocabulary'''
        self.text = self.tokenise_on_punctuation(text)

        for token in self.text:
                self.vocab.append(''.join(token))
        self.trained = True
        return self.vocab


    def tokenise(self, text, use_unk=False):
        '''tokenises wrt train method'''
        if self.trained == False:
            raise RuntimeError('the tokeniser has not been trained yet')
        output = []
        self.text = self.tokenise_on_punctuation(text)

        for token in self.text:
            if token in self.vocab:
                output.append(''.join(token))
            else:
                if use_unk == True:
                    output.append('UNK')
                else:
                    for char in token:
                        output.append(char)    
        return output
    def tokenise_with_count_threshold(self, text, threshold, use_unk = False):
        '''First splits on whitespace, then checks how many times a token
        appeared in train. If appears >= threshold, add to output, otherwise, 
        UNK.'''
        if self.trained == False:
            raise RuntimeError('the tokeniser has not been trained yet')
        output = []
        self.text = self.tokenise_on_punctuation(text)

        for token in self.text:
           if self.vocab.count(token) >= threshold:
               output.append(token)
           else:
               if use_unk == True:
                   output.append('UNK')
               else:
                   for char in token:
                       output.append(char)
        return output
    
    def tokenise_with_freq_threshold(self, text, threshold, use_unk=False):
        '''does the same but with relative frequency of current token in
        training corpus. Ranges between 0 (not found) and 1 (all tokens
        are this token)'''
        if self.trained == False:
            raise RuntimeError('the tokeniser has not been trained yet')
        output = []
        self.text = self.tokenise_on_punctuation(text)

        for token in self.text:
            rel_freq = self.vocab.count(token) / len(self.vocab)
            if rel_freq >= threshold:
                output.append(token)
            else:
                if use_unk == True:
                    output.append('UNK')
                else:
                    for char in token:
                        output.append(char)
        return output


tokeniser = Tokeniser()
print(tokeniser.tokenise_on_punctuation('the cat sat on the mat yesterday'))
tokeniser.train('The cat sat on the mat yesterday')
print(repr(tokeniser.tokenise('the cat sat')))
print(repr(tokeniser.tokenise('the cat sat happily', use_unk = True)))
#print(repr(tokeniser.tokenise("Budget : l’effort demandé aux départements sera réduit «très significativement», annonce Michel Barnier", use_unk=True)))
#print(repr(tokeniser.tokenise_with_count_threshold('the cat is happy when sat', 1)))
#print(repr(tokeniser.tokenise_with_count_threshold('the cat sat', 2, use_unk=True)))
#print(repr(tokeniser.tokenise_with_freq_threshold('the cat sat on the dog', 0.1)))
#print(repr(tokeniser.tokenise_with_freq_threshold('the cat sat on the dog', 0.1, use_unk = True)))

sentence_tokenised = tokeniser.tokenise('the cat was happily ' \
'sat on the mat and felt happy', 2)


def get_stats(corpus_tokenised):
    type_count = len(set(corpus_tokenised)) #n different tokens in corpus    
    token_count = len(corpus_tokenised) #n tokens in the corpus
    token_count_by_length_dict = {n: sum(1 for token in corpus_tokenised if len(token) == n) for n in range(1,17)}
    average_token_count = sum(k * v for k, v in token_count_by_length_dict.items()) / token_count #weighted average
    token_length_std = math.sqrt(sum(((k * v) - average_token_count)** 2 for k, v in token_count_by_length_dict.items()) / token_count) #sd of token count
    return {
        'type_count': type_count,
        'token_count': token_count,
        'type_token_ratio': type_count / token_count,
        'token_count_by_length': token_count_by_length_dict,
        'average_token_length': average_token_count,
        'token_length_std': token_length_std
}
print(get_stats(sentence_tokenised))






