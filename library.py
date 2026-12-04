from pydoc import text
from tkinter import Entry, Label,Tk, Button, StringVar
import tkinter as tk
from tkinter import ttk

window = Tk()
window.title('dict 2')
window.geometry('500x250')

entry = Entry(window)
entry.pack()

result=StringVar()
result_label=(
    Label(window,textvariable=result))
result_label.pack()

button = Button(window, text='translate', command=lambda: search_word())
button.pack()

hausa_dictionary = {
        'water': 'ruwa',
        'food': 'abinci',
        'house': 'gida',
        'mother': 'uwa',
        'father': 'uba',
        'child': 'yaro',
        'sun': 'rana',
        'night': 'dare',
        'fire': 'wuta',
        'dog': 'kare',
        'cat': 'kyanwa',
        'book': 'liffat',
        'school': 'makaranta',
        'love': 'soyayya',
        'friend': 'aboki',
        'person': 'mutum',
        'money': 'kudi',
        'road': 'hanya',
        'market': 'kasuwa',
        'GOD'.lower(): 'ALLAH'
    }
igbo_dictionary={
                'water':'Mmiri',
                'food':'Nri',
                'house':'Ulo',
                'mother':'Nne',
                'father':'Nna',
                'child':'Nwa',
                'sun':'Anyawu',
                'night':'Abali',
                'fire':'Oku',
                'dog':'Nkita',
                'cat':'Nwamba',
                'book':'Akwukwo',
                'school':'Ulo Akwukwo',
                'love':'Ihunanya',
                'friend':'Enyi',
                'person':'Mmadu',
                'money':'Ego',
                'road':'Uzo',
                'market':'Ahia',
                'GOD'.lower():'Chukwu / Chineke',
            }
yoruba_dictionary = {
    'water': 'Omi',
    'food': 'Ounje',
    'house': 'Ile',
    'mother': 'Iya',
    'father': 'Baba',
    'child': 'omo',
    'sun': 'Oorun',
    'night': 'Oru',
    'fire': 'Ina',
    'dog': 'Aja',
    'cat': 'Ologbo',
    'book': 'Iwe',
    'school': 'Ile-eko',
    'love': 'Ife',
    'friend': 'Ore',
    'person': 'Eniyan',
    'money': 'Owo',
    'road': 'Ona',
    'market': 'Oja',
    'GOD'.lower(): 'Alaafia',

}

def search_word():
    word =entry.get().lower().strip()
    languages= dropdown.get()
    dictionaries={
        'hausa':hausa_dictionary,
        'igbo':igbo_dictionary,
        'yoruba':yoruba_dictionary,

    }
    selected_dictionary=dictionaries.get(languages)
    if selected_dictionary is None:
        result.set('not in the dictionary')
    else:
        result.set(selected_dictionary[word])

languages=['hausa','igbo','yoruba']


dropdown=ttk.Combobox(window,
                      values=languages
                      )

dropdown.set('select language: ')
dropdown.pack()


choice=dropdown.get()
print(choice)






window. mainloop()
