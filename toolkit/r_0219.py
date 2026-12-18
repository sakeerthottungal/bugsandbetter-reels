import make_reel, shutil
q1=["\"Per my last email\" is not **clarity**.",["It has cold tones,","raised eyebrows,","and a reply typed in anger."],"But a call takes two minutes.","**Ask. Listen. Clarify.**","That's how you be understood, not just **right**."]
q2=["A meeting with no agenda is not **collaboration**.",["It has wandering talk,","silent screens,","and work piling up."],"But everyone still stays till the end.","**Plan. Share. Finish.**","That's how you respect time, not just **fill calendars**."]
for i,(q,slot) in enumerate(((q1,"am"),(q2,"pm")),1):
    make_reel.render(q,f"reel{i}.mp4",wps=5.5)
    shutil.copy("last.png",f"cover{i}.png")
    make_reel.add_sound(f"reel{i}.mp4",f"reel{i}_snd.mp4")
    shutil.copy(f"reel{i}_snd.mp4",f"../reels/typing_reel_20261219_{slot}_snd.mp4")
    shutil.copy(f"cover{i}.png",f"../reels/cover_20261219_{slot}.png")
    words=sum(len(c.replace('**','').split()) if isinstance(c,str) else sum(len(p.split()) for p in c) for c in q)
    print(slot,words)
