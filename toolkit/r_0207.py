import make_reel, shutil
Q1=["A rota sent at 10 PM is not a **schedule**.",["It has cancelled plans,","scrambled childcare,","and broken sleep."],"But people have lives to **arrange**.","**Plan. Share. Stick.**","That's how you run shifts, not just **fill** them."]
Q2=['"We\'ll discuss your raise later" is not an **answer**.',["It has no date,","no numbers,","and fading hope."],"But even a hard truth beats **waiting**.","**Date. Explain. Follow.**","That's how you keep people, not just **delay** them."]
for i,q in((1,Q1),(2,Q2)):
    print(len(" ".join([q[0],*q[1],*q[2:]]).replace('**.','.').split()))
    make_reel.render(q,f'reel{i}.mp4',wps=5.5)
    shutil.copy('last.png',f'cover{i}.png')
    make_reel.add_sound(f'reel{i}.mp4',f'reel{i}_snd.mp4')
