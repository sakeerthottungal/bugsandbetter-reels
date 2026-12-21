import make_reel, shutil
q1=["\"We've always done it this way\" is not **a reason**.",["It has old habits,","extra steps,","and tired people."],"But one question helps.","**Ask. Test. Change.**","That's how you improve work, not just **repeat it**."]
q2=["The same people covering every holiday is not **teamwork**.",["It has missed dinners,","cancelled plans,","and a quiet grudge."],"But a fair rota helps.","**List. Rotate. Share.**","That's how you lead a team, not just **fill shifts**."]
for i,(q,slot) in enumerate(((q1,"am"),(q2,"pm")),1):
    make_reel.render(q,f"reel{i}.mp4",wps=5.5)
    shutil.copy("last.png",f"cover{i}.png")
    make_reel.add_sound(f"reel{i}.mp4",f"reel{i}_snd.mp4")
    shutil.copy(f"reel{i}_snd.mp4",f"../reels/typing_reel_20261222_{slot}_snd.mp4")
    shutil.copy(f"cover{i}.png",f"../reels/cover_20261222_{slot}.png")
    words=sum(len(c.replace('**','').split()) if isinstance(c,str) else sum(len(p.split()) for p in c) for c in q)
    print(slot,words)
