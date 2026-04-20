import nltk
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
from nltk import pos_tag

text = 'John enjoys playing football while Mary loves reading books in the library.'

#Split text into tokens
tokens = word_tokenize(text) 

#Remove stop words from tokens
stop_words = set(stopwords.words('english'))
filtered_tokens = [word for word in tokens if word.lower() not in stop_words]

#Assign POS tags to the filtered tokens(words)
pos_tags = pos_tag(filtered_tokens)

#List to store final output
final_words = []

lemmatizer = WordNetLemmatizer()

#Applying Lemmatization to the words (Example: playing becomes play)
for word, tag in pos_tags:
    if tag.startswith('N') or tag.startswith('V'):
        lemma = lemmatizer.lemmatize(word, pos=tag[0].lower())
        final_words.append(lemma)

#Outputs
print('Tokens: ', tokens)
print('*******************************')
print('After Stopwords Removal: ', filtered_tokens)
print('*******************************')
print('Final Words (Lemmatization + Nouns and Verbs): ', final_words)