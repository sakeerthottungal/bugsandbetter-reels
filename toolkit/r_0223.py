import make_reel, shutil
q1=["\"Maybe next quarter\" is not **an answer**.",["It has a promised bonus,","a plan made around it,","and a quiet loss of trust."],"But a date helps.","**Decide. Write. Pay.**","That's how you keep a promise, not just **make one**."]
q2=["A new rule by email is not **communication**.",["It has no reason,","no questions allowed,","and a team that guesses why."],"But one line of why helps.","**Explain. Listen. Adjust.**","That's how you change a rule, not just **announce it**."]
for i,(q,slot) in enumerate(((q1,"am"),(q2,"pm")),1):
    make_reel.render(q,f"reel{i}.mp4",wps=5.5)
    shutil.copy("last.png",f"cover{i}.png")
    make_reel.add_sound(f"reel{i}.mp4",f"reel{i}_snd.mp4")
    shutil.copy(f"reel{i}_snd.mp4",f"../reels/typing_reel_20261223_{slot}_snd.mp4")
    shutil.copy(f"cover{i}.png",f"../reels/cover_20261223_{slot}.png")
    words=sum(len(c.replace('**','').split()) if isinstance(c,str) else sum(len(p.split()) for p in c) for c in q)
    print(slot,words)
