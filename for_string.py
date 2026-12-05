#programm sõnas olevate tähtede jaoks

text = "hello"

""" for i in text:
    print(i) """


#Prindi sõne tagurpidi, iga täht kuvada eraldi reale.
#len length

for letter in range(len(text) -1, -1, -1):
    print(text[letter])

