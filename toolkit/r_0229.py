import make_reel, shutil
q1=["\"Do more with less\" is not **strategy**.",["It has fewer people,","the same targets,","and tired teams."],"But burnout is not a plan.","**Cut. Prioritise. Explain.**","That's how you lead through a budget, not just **shrink a team**."]
q2=["A sudden office mandate is not **culture**.",["It has longer commutes,","no reason given,","and lost trust."],"But people follow reasons.","**Explain. Listen. Adjust.**","That's how you change habits, not just **enforce rules**."]
for i,(q,slot) in enumerate(((q1,"am"),(q2,"pm")),1):
    make_reel.render(q,f"reel{i}.mp4",wps=5.5)
    shutil.copy("last.png",f"cover{i}.png")
    make_reel.add_sound(f"reel{i}.mp4",f"reel{i}_snd.mp4")
    shutil.copy(f"reel{i}_snd.mp4",f"../reels/typing_reel_20261229_{slot}_snd.mp4")
    shutil.copy(f"cover{i}.png",f"../reels/cover_20261229_{slot}.png")
    words=sum(len(c.replace('**','').split()) if isinstance(c,str) else sum(len(p.split()) for p in c) for c in q)
    print(slot,words)
