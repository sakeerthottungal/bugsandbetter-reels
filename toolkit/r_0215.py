import make_reel, shutil
q1=["\"Don't worry, I fixed it\" is not **help**.",["It has silent edits,","a redone file,","and the same mistake next week."],"But showing me takes five minutes.","**Show. Explain. Trust.**","That's how you grow people, not just **patch work**."]
q2=["\"We want your ideas\" is not **listening**.",["It has a long survey,","a nice slide,","and no reply."],"But even a no is an answer.","**Ask. Answer. Act.**","That's how you hear people, not just **collect**."]
for i,(q,slot) in enumerate(((q1,"am"),(q2,"pm")),1):
    make_reel.render(q,f"reel{i}.mp4",wps=5.5)
    shutil.copy("last.png",f"cover{i}.png")
    make_reel.add_sound(f"reel{i}.mp4",f"reel{i}_snd.mp4")
    shutil.copy(f"reel{i}_snd.mp4",f"../reels/typing_reel_20261215_{slot}_snd.mp4")
    shutil.copy(f"cover{i}.png",f"../reels/cover_20261215_{slot}.png")
    words=sum(len(c.replace('**','').split()) if isinstance(c,str) else sum(len(p.split()) for p in c) for c in q)
    print(slot,words)
