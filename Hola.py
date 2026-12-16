


def translator(language):
    translations = {
  'spanish': {'hello': 'hola', 'goodbye': 'adiós', 'thank you': 'gracias'},
  'french': {'hello': 'bonjour', 'goodbye': 'au revoir', 'thank you': 'merci'},
  'italian': {'hello': 'ciao', 'goodbye': 'arrivederci', 'thank you': 'grazie'}
    }
    def  translate_word(word):
        translate = translations[language]
        return translate.get(word, 'No sé esa palabra')

    return translate_word
translate_to_spanish = translator('spanish')
translate_to_french = translator('french')
translate_to_italian = translator('italian')
print(translate_to_spanish('hello'))
print(translate_to_spanish('cat'))
print(translate_to_italian('thank you'))
    #another way using if,else:
   ### def  translate_word(word):
        ##translate = translations[language]
       # if word in translate:
           # return translate[word]
        #else:
           # return 'No sé esa palabra'####


