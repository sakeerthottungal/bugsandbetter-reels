import make_reel, shutil
q1=["Sunday night dread is not **laziness**.",["It has a tight chest,","replayed emails,","and a Monday you fear."],"But dread is a signal, not weakness.","**Ask. Listen. Fix.**","That's how you keep a team, not just **fill a schedule**."]
q2=["A first day alone is not **onboarding**.",["It has no laptop,","no buddy,","and lunch at the desk."],"But new hires remember day one.","**Greet. Pair. Guide.**","That's how you welcome talent, not just **hire it**."]
for i,(q,slot) in enumerate(((q1,"am"),(q2,"pm")),1):
    make_reel.render(q,f"reel{i}.mp4",wps=5.5)
    shutil.copy("last.png",f"cover{i}.png")
    make_reel.add_sound(f"reel{i}.mp4",f"reel{i}_snd.mp4")
    shutil.copy(f"reel{i}_snd.mp4",f"../reels/typing_reel_20261211_{slot}_snd.mp4")
    shutil.copy(f"cover{i}.png",f"../reels/cover_20261211_{slot}.png")
