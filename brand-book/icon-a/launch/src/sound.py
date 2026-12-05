# Synthesises the key-click soundtrack for post 1 (no samples used). Usage: python3 sound.py <out.wav>
import sys, wave, numpy as np
SR=44100; D=8.0; rng=np.random.default_rng(7); a=np.zeros(int(SR*D))
def add(t,sig,g=1.0):
    i=int(t*SR); n=min(len(sig),len(a)-i); a[i:i+n]+=sig[:n]*g
def click(f=190,g=1.0):
    n=int(SR*.09); t=np.arange(n)/SR
    noise=rng.standard_normal(n); noise=np.convolve(noise,np.ones(6)/6,'same')      # soften the hiss
    return g*(0.55*noise*np.exp(-t/0.006)+0.9*np.sin(2*np.pi*f*t)*np.exp(-t/0.018)+0.25*np.sin(2*np.pi*f*2.7*t)*np.exp(-t/0.01))
K=[1.0,1.2,1.36,1.58,1.72,1.91,2.15]; B=[3.2,3.305,3.41,3.515,3.62,3.725]
for k in K: add(k,click(180+rng.uniform(-25,25),rng.uniform(.8,1.0)),.55)
for b in B: add(b,click(240+rng.uniform(-20,20),rng.uniform(.6,.8)),.42)
add(4.45,click(120,1.0),.8)                                                           # the cursor locks in as the full stop
n=int(SR*.9); t=np.arange(n)/SR                                                       # the cut to the big icon
add(5.0,np.sin(2*np.pi*(58+30*np.exp(-t/0.05))*t)*np.exp(-t/0.22),.9)
add(5.0,np.convolve(rng.standard_normal(n),np.ones(40)/40,'same')*np.exp(-t/0.08),.9)
a=a/np.max(np.abs(a))*0.8
w=wave.open(sys.argv[1],'wb'); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((a*32767).astype('<i2').tobytes()); w.close()
