import make_reel, shutil
q1=["\"We can't lose you here\" is not **praise**.",["It has missed promotions,","new juniors to train,","and the same desk."],"But nobody stays parked forever.","**Train. Backup. Promote.**","That's how you keep people, not just **hold** them."]
q2=["\"Be grateful you have a job\" is not **leadership**.",["It has swallowed questions,","quiet fear,","and a secret job search."],"But fear never earns real effort.","**Hear. Fix. Respect.**","That's how you earn loyalty, not just **silence**."]
for i,(q,slot) in enumerate(((q1,"am"),(q2,"pm")),1):
    make_reel.render(q,f"reel{i}.mp4",wps=5.5)
    shutil.copy("last.png",f"cover{i}.png")
    make_reel.add_sound(f"reel{i}.mp4",f"reel{i}_snd.mp4")
    shutil.copy(f"reel{i}_snd.mp4",f"../reels/typing_reel_20261217_{slot}_snd.mp4")
    shutil.copy(f"cover{i}.png",f"../reels/cover_20261217_{slot}.png")
    words=sum(len(c.replace('**','').split()) if isinstance(c,str) else sum(len(p.split()) for p in c) for c in q)
    print(slot,words)
