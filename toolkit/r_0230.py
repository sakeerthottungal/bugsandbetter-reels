import make_reel, shutil
q1=["\"Check your inbox\" is not **communication**.",["It has buried tasks,","missed details,","and repeated questions."],"But one clear message works.","**Say. Confirm. Follow up.**","That's how you give direction, not just **send emails**."]
q2=["Silence after an interview is not **process**.",["It has waiting,","refreshed inboxes,","and no closure."],"But a no is kinder.","**Reply. Reject. Respect.**","That's how you hire, not just **fill seats**."]
for i,(q,slot) in enumerate(((q1,"am"),(q2,"pm")),1):
    make_reel.render(q,f"reel{i}.mp4",wps=5.5)
    shutil.copy("last.png",f"cover{i}.png")
    make_reel.add_sound(f"reel{i}.mp4",f"reel{i}_snd.mp4")
    shutil.copy(f"reel{i}_snd.mp4",f"../reels/typing_reel_20261230_{slot}_snd.mp4")
    shutil.copy(f"cover{i}.png",f"../reels/cover_20261230_{slot}.png")
    words=sum(len(c.replace('**','').split()) if isinstance(c,str) else sum(len(p.split()) for p in c) for c in q)
    print(slot,words)
