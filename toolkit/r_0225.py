import make_reel, shutil
q1=["\"Let's circle back\" is not **an answer**.",["It has no date,","no owner,","and a team still waiting."],"But silence feels like a no.","**Decide. Assign. Date.**","That's how you close a topic, not just **park it**."]
q2=["A pile waiting after leave is not **a welcome**.",["It has full inboxes,","open tickets,","and nobody who covered."],"But rest should not cost this.","**Plan. Cover. Brief.**","That's how you support a break, not just **grant it**."]
for i,(q,slot) in enumerate(((q1,"am"),(q2,"pm")),1):
    make_reel.render(q,f"reel{i}.mp4",wps=5.5)
    shutil.copy("last.png",f"cover{i}.png")
    make_reel.add_sound(f"reel{i}.mp4",f"reel{i}_snd.mp4")
    shutil.copy(f"reel{i}_snd.mp4",f"../reels/typing_reel_20261225_{slot}_snd.mp4")
    shutil.copy(f"cover{i}.png",f"../reels/cover_20261225_{slot}.png")
    words=sum(len(c.replace('**','').split()) if isinstance(c,str) else sum(len(p.split()) for p in c) for c in q)
    print(slot,words)
