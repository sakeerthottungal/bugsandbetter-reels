import make_reel, shutil
q1=["Feedback only when things go wrong is not **feedback**.",["It has silence,","dread,","and guessing games."],"But early words help.","**Notice. Say it. Repeat.**","That's how you grow people, not just **catch mistakes**."]
q2=["Moving goals mid-quarter is not **agility**.",["It has wasted effort,","quiet frustration,","and lost trust."],"But a heads-up helps.","**Tell. Explain. Reset.**","That's how you lead change, not just **announce it**."]
for i,(q,slot) in enumerate(((q1,"am"),(q2,"pm")),1):
    make_reel.render(q,f"reel{i}.mp4",wps=5.5)
    shutil.copy("last.png",f"cover{i}.png")
    make_reel.add_sound(f"reel{i}.mp4",f"reel{i}_snd.mp4")
    shutil.copy(f"reel{i}_snd.mp4",f"../reels/typing_reel_20270104_{slot}_snd.mp4")
    shutil.copy(f"cover{i}.png",f"../reels/cover_20270104_{slot}.png")
    words=sum(len(c.replace('**','').split()) if isinstance(c,str) else sum(len(p.split()) for p in c) for c in q)
    print(slot,words)
