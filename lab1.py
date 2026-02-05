import numpy as np
import sounddevice as sd
sample_rate=44100
duration=2
t=np.linspace(0,duration,int(sample_rate*duration))
frequency=440.0
sine_wave=np.sin(2*np.pi*frequency*t)
print("===Audio aynthesis===")
sd.play(sine_wave,sample_rate)
sd.wait()
print("sine wave")
sd.play(np.sign(sine_wave),sample_rate)
sd.wait()
print("square wave")
sd.play(2*np.abs(2*(t*frequency-np.floor(t*frequency+0.5)))-1,sample_rate)
sd.wait()
print("triangle wave")
print("===Audio manipulation===")
sd.play(sine_wave*0.3,sample_rate)
sd.wait()
print("volume changed")
sd.play(sine_wave[::-1],sample_rate)
sd.wait()
print("Reverse audio")
fade_samples=int(0.5*sample_rate)
fade_in=np.linspace(0,1,fade_samples)
faded=sine_wave.copy()
faded[:fade_samples]*=fade_in
sd.play(faded,sample_rate)
sd.wait()
print("fade effect")

