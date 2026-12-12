import make_reel, shutil
q1=["\"Any update?\" at 11 PM is not **follow-up**.",["It has a buzzing phone,","a racing mind,","and broken sleep."],"But most updates can wait till morning.","**Pause. Schedule. Send.**","That's how you follow up, not just **hover**."]
q2=["\"Are you really sick?\" is not **concern**.",["It has doubtful looks,","guilty texts,","and fevers at desks."],"But sick people need rest, not questions.","**Trust. Cover. Rest.**","That's how you care for a team, not just **police it**."]
for i,(q,slot) in enumerate(((q1,"am"),(q2,"pm")),1):
    make_reel.render(q,f"reel{i}.mp4",wps=5.5)
    shutil.copy("last.png",f"cover{i}.png")
    make_reel.add_sound(f"reel{i}.mp4",f"reel{i}_snd.mp4")
    shutil.copy(f"reel{i}_snd.mp4",f"../reels/typing_reel_20261213_{slot}_snd.mp4")
    shutil.copy(f"cover{i}.png",f"../reels/cover_20261213_{slot}.png")
    words=sum(len(c.replace('**','').split()) if isinstance(c,str) else sum(len(p.split()) for p in c) for c in q)
    print(slot,words)
