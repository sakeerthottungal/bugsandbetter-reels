import make_reel, shutil
q1=["\"Great idea, let me add...\" is not **teamwork**.",["It has repeated words,","a different name on it,","and a quiet room."],"But one line fixes it.","**Credit. Name. Repeat.**","That's how you build trust, not just **a good look**."]
q2=["\"We're like a family\" is not **culture**.",["It has unpaid extras,","guilt for saying no,","and no clear boundaries."],"But families don't send invoices.","**Respect. Pay. Rest.**","That's how you earn loyalty, not just **demand it**."]
for i,(q,slot) in enumerate(((q1,"am"),(q2,"pm")),1):
    make_reel.render(q,f"reel{i}.mp4",wps=5.5)
    shutil.copy("last.png",f"cover{i}.png")
    make_reel.add_sound(f"reel{i}.mp4",f"reel{i}_snd.mp4")
    shutil.copy(f"reel{i}_snd.mp4",f"../reels/typing_reel_20261220_{slot}_snd.mp4")
    shutil.copy(f"cover{i}.png",f"../reels/cover_20261220_{slot}.png")
    words=sum(len(c.replace('**','').split()) if isinstance(c,str) else sum(len(p.split()) for p in c) for c in q)
    print(slot,words)
