import make_reel, shutil
q1=["A 'quick call' with no agenda is not **a quick call**.",["It has surprise topics,","no prep time,","and a racing heart."],"But one line helps.","**Name it. Time it. Send it.**","That's how you call someone, not just **ambush them**."]
q2=["Praise only in the annual review is not **recognition**.",["It has forgotten wins,","quiet effort,","and a tired team."],"But thanks cost nothing.","**Notice. Say it. Say it now.**","That's how you appreciate people, not just **rate them**."]
for i,(q,slot) in enumerate(((q1,"am"),(q2,"pm")),1):
    make_reel.render(q,f"reel{i}.mp4",wps=5.5)
    shutil.copy("last.png",f"cover{i}.png")
    make_reel.add_sound(f"reel{i}.mp4",f"reel{i}_snd.mp4")
    shutil.copy(f"reel{i}_snd.mp4",f"../reels/typing_reel_20270101_{slot}_snd.mp4")
    shutil.copy(f"cover{i}.png",f"../reels/cover_20270101_{slot}.png")
    words=sum(len(c.replace('**','').split()) if isinstance(c,str) else sum(len(p.split()) for p in c) for c in q)
    print(slot,words)
