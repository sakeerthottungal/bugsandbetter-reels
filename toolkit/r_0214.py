import make_reel, shutil
q1=["\"Can you move your leave?\" is not a **small ask**.",["It has booked tickets,","a packed bag,","and a let-down family."],"But approved should mean approved.","**Plan. Cover. Honour.**","That's how you lead, not just **fill shifts**."]
q2=["Correcting someone in front of everyone is not **coaching**.",["It has hot cheeks,","a silent room,","and one less voice."],"But private feedback lands better.","**Wait. Ask. Explain.**","That's how you teach, not just **embarrass**."]
for i,(q,slot) in enumerate(((q1,"am"),(q2,"pm")),1):
    make_reel.render(q,f"reel{i}.mp4",wps=5.5)
    shutil.copy("last.png",f"cover{i}.png")
    make_reel.add_sound(f"reel{i}.mp4",f"reel{i}_snd.mp4")
    shutil.copy(f"reel{i}_snd.mp4",f"../reels/typing_reel_20261214_{slot}_snd.mp4")
    shutil.copy(f"cover{i}.png",f"../reels/cover_20261214_{slot}.png")
    words=sum(len(c.replace('**','').split()) if isinstance(c,str) else sum(len(p.split()) for p in c) for c in q)
    print(slot,words)
