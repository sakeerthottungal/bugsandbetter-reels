import make_reel, shutil
q1=["\"Just stay back today\" is not **a favour**.",["It has a daily habit,","a cold dinner,","and no hours on record."],"But today quietly becomes every day.","**Ask. Plan. Pay.**","That's how you request extra time, not just **expect it**."]
q2=["Back-to-back meetings are not **productivity**.",["It has no break,","no notes,","and real work done at night."],"But a ten-minute gap helps.","**Shorten. Space. Decide.**","That's how you run a day, not just **fill a calendar**."]
for i,(q,slot) in enumerate(((q1,"am"),(q2,"pm")),1):
    make_reel.render(q,f"reel{i}.mp4",wps=5.5)
    shutil.copy("last.png",f"cover{i}.png")
    make_reel.add_sound(f"reel{i}.mp4",f"reel{i}_snd.mp4")
    shutil.copy(f"reel{i}_snd.mp4",f"../reels/typing_reel_20261224_{slot}_snd.mp4")
    shutil.copy(f"cover{i}.png",f"../reels/cover_20261224_{slot}.png")
    words=sum(len(c.replace('**','').split()) if isinstance(c,str) else sum(len(p.split()) for p in c) for c in q)
    print(slot,words)
