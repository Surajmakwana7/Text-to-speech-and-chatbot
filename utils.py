import torch
from TTS.api import TTS
import json
import sys
import soundfile as sf
from transformers import AutoTokenizer
from transformers import AutoModel
from transformers import pipeline
import numpy as np
from scipy.io.wavfile import write
import re

import os

def ensure_dir(file_path):
    os.makedirs(os.path.dirname(file_path), exist_ok=True)


# ✅ Monkey-patch torch.load globally
_original_load = torch.load

def patched_load(*args, **kwargs):
    kwargs.setdefault('weights_only', False)
    kwargs.setdefault('map_location',torch.device('cpu'))
    # Override weights_only globally
    return _original_load(*args, **kwargs)

torch.load = patched_load

# ✅ Device configuration (use CPU)
device = torch.device("cpu")



def text_to_english_speech(language,text):

    # ✅ Use the Tacotron2-DDC model
    tts = TTS("tts_models/en/ljspeech/tacotron2-DDC")
    
    voice_reference="sample_voice/english-sample.wav"
    # ✅ Input text
    output_file = f"output/{language}.wav"
    ensure_dir(output_file)

    # ✅ Generate the audio and save it
    tts.tts_to_file(text=text, file_path=output_file, speaker_wav=voice_reference)
    
    print( 'output file genearted successfully' )
    
    
def text_to_french_speech(language,text):
        
    # ✅ Load the French Tacotron2-DDC model
    tts = TTS("tts_models/fr/css10/vits")

    voice_reference="sample_voice/french-sample.wav"
    output_file = f"output/{language}.wav"
    ensure_dir(output_file)

    # ✅ Generate and save the speech
    tts.tts_to_file(text=text, file_path=output_file,speaker_wav=voice_reference)
    
    print( 'output file genearted successfully' )
    
    
    
def text_to_german_speech(language,text):
        
    # ✅ Load the French Tacotron2-DDC model
    tts = TTS("tts_models/de/thorsten/vits")

    voice_reference="sample_voice/german-sample.wav"
    output_file = f"output/{language}.wav"
    ensure_dir(output_file)

    # ✅ Generate and save the speech
    tts.tts_to_file(text=text,file_path=output_file,speaker_wav=voice_reference)
    
    print( 'output file genearted successfully' )
    
    
def text_to_spanish_speech(language,text):

    
        
   # ✅ Load the Spanish VITS model
    tts = TTS("tts_models/es/css10/vits")

    voice_reference="sample_voice/spanish-sample.wav"
    output_file = f"output/{language}.wav"
    ensure_dir(output_file)

    # ✅ Generate and save the audio
    tts.tts_to_file(text=text, file_path=output_file,speaker_wav=voice_reference) 
    
    print( 'output file genearted successfully' )
    
    
def text_to_italian_speech(language,text):

   
        
    # ✅ Load Coqui-XTTS model
    tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2")

    # ✅ Italian language with a default female voice
    voice_reference = "sample_voice/italian-sample-voice.wav"
    ensure_dir(output_file)
    
    output_file=f'output/{language}.wav'

    # ✅ Use Italian voice cloning
    tts.tts_to_file(
        text=text,
        file_path=output_file,
        speaker_wav=voice_reference,  # Female voice reference
        language="it"
    )

    print( 'output file genearted successfully' )

def text_to_arabic_speech(language,text):

   
        
    # ✅ Load Coqui-XTTS model
    tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2")

    # ✅ Italian language with a default female voice
    voice_reference = "sample_voice/arabic-sample-voice.wav"
    
    output_file=f'output/{language}.wav'
    ensure_dir(output_file)

    # ✅ Use Italian voice cloning
    tts.tts_to_file(
        text=text,
        file_path=output_file,
        speaker_wav=voice_reference,  # Female voice reference
        language="ar"
    )

    print( 'output file genearted successfully' )

def text_to_turkish_speech(language,text):

   
        
    # ✅ Load Coqui-XTTS model
    tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2")

    # ✅ Italian language with a default female voice
    voice_reference = "sample_voice/turkish-sample-voice.wav"
    ensure_dir(output_file)
    
    output_file=f'output/{language}.wav'

    # ✅ Use Italian voice cloning
    tts.tts_to_file(
        text=text,
        file_path=output_file,
        speaker_wav=voice_reference,  # Female voice reference
        language="tr"
    )
    
    print( 'output file genearted successfully' )
    
def text_to_persian_speech(language,text):

    return 'this lanaguage not supported'

    # file_path='data.json'
    # with open(file_path,'r') as f:
    #     json_data=json.load(f)
    #     text=json_data['data']
        
    # # ✅ Load Coqui-XTTS model
    # tts = TTS("tts_models/multilingual/multi-dataset/xtts_v2")

    # # ✅ Italian language with a default female voice
    # voice_reference = "sample_voice/persian-sample-voice.wav"
    
    # output_file=f'output/{language}.wav'

    # # ✅ Use Italian voice cloning
    # tts.tts_to_file(
    #     text=text,
    #     file_path=output_file,
    #     speaker_wav=voice_reference,  # Female voice reference
    #     language="fr"
    # )    
    
    
# def text_to_Hebrew_speech(language,text):

     
#     try:
#         # Load Hebrew TTS Model
#         tts_pipeline = pipeline("text-to-speech", model="facebook/mms-tts-heb")
        
#         # Generate speech
#         output = tts_pipeline(text)
        
#         # Extract audio waveform and ensure it's a NumPy array
#         audio_waveform = np.array(output["audio"], dtype=np.float32)
        
#         # Ensure waveform is 1D
#         if len(audio_waveform.shape) > 1:
#             audio_waveform = audio_waveform.squeeze()
        
#         # Normalize to 16-bit PCM
#         audio_waveform = (audio_waveform * 32767).astype(np.int16)
        
#         # Save using scipy.io.wavfile
#         write(f'output/{language}.wav', 16000, audio_waveform)  

        
#         print( 'output file genearted successfully' )  
#     except Exception as e:
#         print ("please eneter valid Hebrew langugae text")
#         sys.exit(1)




   


 
 
 
    




















