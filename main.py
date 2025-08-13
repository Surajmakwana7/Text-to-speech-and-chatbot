from utils import text_to_english_speech,text_to_french_speech,text_to_german_speech,text_to_spanish_speech,text_to_italian_speech
from utils import text_to_persian_speech,text_to_arabic_speech,text_to_turkish_speech
import sys
import json




try:
    
    # argv1,argv2=sys.argv   
    
    # for local
    argv1,argv2,argv3=sys.argv
    
except Exception as e:
    print('please provide input file and output folder name')
    sys.exit(1)


# with open(f'{argv1}','r') as f :

# for local
with open(f'{argv2}','r',encoding='utf-8') as f :
    
    data=json.load(f)
    language=data['language']
    text=data['text']


# language='English'
# language='French'
# language='German'
# language='Spanish'
# language='Italian'
# language='Arabic'
# language='Turkish'
# language='Persian'
# language='Hebrew'


if language=='English':
    text_to_english_speech(language,text)
    
elif language=='French':
    text_to_french_speech(language,text)    
    
elif language=='German':
    text_to_german_speech(language,text)
    
elif language=='Spanish':
    text_to_spanish_speech(language,text)            
    
elif language=='Italian':    
    text_to_italian_speech(language,text)
    
elif language=='Arabic':    
    text_to_arabic_speech(language,text)    
    
elif language=='Turkish':    
    text_to_turkish_speech(language,text)        
    
elif language=='Persian':    
    text_to_persian_speech(language,text)      
       
elif language=='Hebrew':    
    text_to_Hebrew_speech(language,text)         
    
else:
    print('please enter valid language')
    sys.exit(1)    