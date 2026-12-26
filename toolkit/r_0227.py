import make_reel, shutil
q1=["A new title is not a **promotion**.",["It has bigger tasks,","more people to chase,","and the same salary."],"But titles don't pay rent.","**Define. Pay. Recognise.**","That's how you promote someone, not just **rename them**."]
q2=["\"Other duties as assigned\" is not a **job description**.",["It has no limits,","no priorities,","and a growing pile."],"But people need clear edges.","**Define. Review. Rebalance.**","That's how you share work, not just **hand it down**."]
for i,(q,slot) in enumerate(((q1,"am"),(q2,"pm")),1):
    make_reel.render(q,f"reel{i}.mp4",wps=5.5)
    shutil.copy("last.png",f"cover{i}.png")
    make_reel.add_sound(f"reel{i}.mp4",f"reel{i}_snd.mp4")
    shutil.copy(f"reel{i}_snd.mp4",f"../reels/typing_reel_20261227_{slot}_snd.mp4")
    shutil.copy(f"cover{i}.png",f"../reels/cover_20261227_{slot}.png")
    words=sum(len(c.replace('**','').split()) if isinstance(c,str) else sum(len(p.split()) for p in c) for c in q)
    print(slot,words)
