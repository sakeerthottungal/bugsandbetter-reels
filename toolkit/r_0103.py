import make_reel, shutil
q1=["Mandatory fun is not **team building**.",["It has weekend hours,","forced smiles,","and zero choice."],"But optional works better.","**Invite. Ask. Respect.**","That's how you build a team, not just **fill a calendar**."]
q2=["An unclear job scope is not **flexibility**.",["It has extra tasks,","blurry limits,","and no credit."],"But a list helps.","**Define. Agree. Update.**","That's how you share work, not just **pile it on**."]
for i,(q,slot) in enumerate(((q1,"am"),(q2,"pm")),1):
    make_reel.render(q,f"reel{i}.mp4",wps=5.5)
    shutil.copy("last.png",f"cover{i}.png")
    make_reel.add_sound(f"reel{i}.mp4",f"reel{i}_snd.mp4")
    shutil.copy(f"reel{i}_snd.mp4",f"../reels/typing_reel_20270103_{slot}_snd.mp4")
    shutil.copy(f"cover{i}.png",f"../reels/cover_20270103_{slot}.png")
    words=sum(len(c.replace('**','').split()) if isinstance(c,str) else sum(len(p.split()) for p in c) for c in q)
    print(slot,words)
