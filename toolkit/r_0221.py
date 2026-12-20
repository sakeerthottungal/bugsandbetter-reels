import make_reel, shutil
q1=["\"We discussed it verbally\" is not **an agreement**.",["It has no date,","no notes,","and two memories."],"But two lines fix it.","**Write. Confirm. Share.**","That's how you keep promises, not just **make them**."]
q2=["A late salary is not **a small delay**.",["It has missed rent dates,","awkward favours,","and a quiet loss of trust."],"But one honest update helps.","**Warn. Explain. Pay.**","That's how you respect people, not just **their output**."]
for i,(q,slot) in enumerate(((q1,"am"),(q2,"pm")),1):
    make_reel.render(q,f"reel{i}.mp4",wps=5.5)
    shutil.copy("last.png",f"cover{i}.png")
    make_reel.add_sound(f"reel{i}.mp4",f"reel{i}_snd.mp4")
    shutil.copy(f"reel{i}_snd.mp4",f"../reels/typing_reel_20261221_{slot}_snd.mp4")
    shutil.copy(f"cover{i}.png",f"../reels/cover_20261221_{slot}.png")
    words=sum(len(c.replace('**','').split()) if isinstance(c,str) else sum(len(p.split()) for p in c) for c in q)
    print(slot,words)
