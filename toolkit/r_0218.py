import make_reel, shutil
q1=["\"Use it or lose it\" is not a **leave plan**.",["It has blocked dates,","full rotas,","and days that vanish."],"But those days were already earned.","**Plan. Cover. Approve.**","That's how you protect rest, not just **rotas**."]
q2=["Going cold after someone resigns is not **professional**.",["It has skipped invites,","short replies,","and a lonely last month."],"But people remember how they left.","**Thank. Include. Celebrate.**","That's how you part well, not just **replace**."]
for i,(q,slot) in enumerate(((q1,"am"),(q2,"pm")),1):
    make_reel.render(q,f"reel{i}.mp4",wps=5.5)
    shutil.copy("last.png",f"cover{i}.png")
    make_reel.add_sound(f"reel{i}.mp4",f"reel{i}_snd.mp4")
    shutil.copy(f"reel{i}_snd.mp4",f"../reels/typing_reel_20261218_{slot}_snd.mp4")
    shutil.copy(f"cover{i}.png",f"../reels/cover_20261218_{slot}.png")
    words=sum(len(c.replace('**','').split()) if isinstance(c,str) else sum(len(p.split()) for p in c) for c in q)
    print(slot,words)
