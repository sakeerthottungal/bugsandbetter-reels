import make_reel, shutil
q1=["A reorg called an 'exciting opportunity' is not **good news**.",["It has new bosses,","blurry roles,","and a nervous team."],"But silence feels worse.","**Explain. Reassure. Follow up.**","That's how you change a team, not just **shake it**."]
q2=["Training your replacement is not **a promotion**.",["It has extra hours,","hidden worry,","and no promises."],"But you deserve straight answers.","**Ask. Clarify. Get it written.**","That's how you protect yourself, not just **hope**."]
for i,(q,slot) in enumerate(((q1,"am"),(q2,"pm")),1):
    make_reel.render(q,f"reel{i}.mp4",wps=5.5)
    shutil.copy("last.png",f"cover{i}.png")
    make_reel.add_sound(f"reel{i}.mp4",f"reel{i}_snd.mp4")
    shutil.copy(f"reel{i}_snd.mp4",f"../reels/typing_reel_20270102_{slot}_snd.mp4")
    shutil.copy(f"cover{i}.png",f"../reels/cover_20270102_{slot}.png")
    words=sum(len(c.replace('**','').split()) if isinstance(c,str) else sum(len(p.split()) for p in c) for c in q)
    print(slot,words)
