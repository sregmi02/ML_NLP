import spacy

nlp = spacy.load('en_core_web_sm')

text = 'Chris met Alex at Apple headquarters in California. He told him about the new iPhone launch.'

doc = nlp(text)

#Named Entity Recognition
print("Named Entities: ")
for ent in doc.ents:
    print(f"{ent.text} - {ent.label_}")

#Pronoun Ambiguity:
pronouns = {'he', 'she', 'they'}
if any(token.text.lower() in pronouns for token in doc):
    print("Warning: Possible pronoun ambiguity detected")
