import make_reel, shutil
q1=["An extended probation is not **caution**.",["It has no feedback,","no checklist,","and no end date."],"But people can't fix the unseen.","**Name it. Measure it. Close it.**","That's how you assess someone, not just **keep them waiting**."]
q2=["A cancelled training is not **saving time**.",["It has skipped skills,","repeated mistakes,","and tired teams."],"But growth needs protected hours.","**Schedule. Protect. Follow up.**","That's how you build a team, not just **fill a calendar**."]
for i,(q,slot) in enumerate(((q1,"am"),(q2,"pm")),1):
    make_reel.render(q,f"reel{i}.mp4",wps=5.5)
    shutil.copy("last.png",f"cover{i}.png")
    make_reel.add_sound(f"reel{i}.mp4",f"reel{i}_snd.mp4")
    shutil.copy(f"reel{i}_snd.mp4",f"../reels/typing_reel_20261228_{slot}_snd.mp4")
    shutil.copy(f"cover{i}.png",f"../reels/cover_20261228_{slot}.png")
    words=sum(len(c.replace('**','').split()) if isinstance(c,str) else sum(len(p.split()) for p in c) for c in q)
    print(slot,words)
