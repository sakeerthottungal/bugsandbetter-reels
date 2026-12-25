import make_reel, shutil
q1=["A meeting invite five minutes before is not **planning**.",["It has no agenda,","no prep time,","and a task left half done."],"But people can't prepare for surprises.","**Invite. Brief. Prepare.**","That's how you run a meeting, not just **call one**."]
q2=["A weekend \"check your mail\" is not **flexibility**.",["It has a phone in hand,","a distracted family,","and no real day off."],"But rest only counts uninterrupted.","**Plan. Hand off. Switch off.**","That's how you protect rest, not just **announce it**."]
for i,(q,slot) in enumerate(((q1,"am"),(q2,"pm")),1):
    make_reel.render(q,f"reel{i}.mp4",wps=5.5)
    shutil.copy("last.png",f"cover{i}.png")
    make_reel.add_sound(f"reel{i}.mp4",f"reel{i}_snd.mp4")
    shutil.copy(f"reel{i}_snd.mp4",f"../reels/typing_reel_20261226_{slot}_snd.mp4")
    shutil.copy(f"cover{i}.png",f"../reels/cover_20261226_{slot}.png")
    words=sum(len(c.replace('**','').split()) if isinstance(c,str) else sum(len(p.split()) for p in c) for c in q)
    print(slot,words)
