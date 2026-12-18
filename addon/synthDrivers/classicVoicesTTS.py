try:
 from synthDriverHandler import SynthDriver
except Exception:
 SynthDriver=object
class SynthDriver(SynthDriver):
 name="classicVoicesTTS"
 description="Classic Voices TTS"
 supportedSettings=()
 @classmethod
 def check(cls): return True
 def speak(self,speechSequence): pass
 def cancel(self): pass
 def pause(self,switch): pass
