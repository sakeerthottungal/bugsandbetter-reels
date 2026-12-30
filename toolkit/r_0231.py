import make_reel, shutil
q1=["New Year targets are not **a plan**.",["They have bigger numbers,","the same team,","and no extra budget."],"But a goal needs resources.","**Ask. Fund. Review.**","That's how you set goals, not just **announce them**."]
q2=["A handover with no notes is not **a handover**.",["It has missing files,","lost context,","and angry clients."],"But ten lines help.","**Write. Share. Check.**","That's how you leave a role, not just **disappear from it**."]
for i,(q,slot) in enumerate(((q1,"am"),(q2,"pm")),1):
    make_reel.render(q,f"reel{i}.mp4",wps=5.5)
    shutil.copy("last.png",f"cover{i}.png")
    make_reel.add_sound(f"reel{i}.mp4",f"reel{i}_snd.mp4")
    shutil.copy(f"reel{i}_snd.mp4",f"../reels/typing_reel_20261231_{slot}_snd.mp4")
    shutil.copy(f"cover{i}.png",f"../reels/cover_20261231_{slot}.png")
    words=sum(len(c.replace('**','').split()) if isinstance(c,str) else sum(len(p.split()) for p in c) for c in q)
    print(slot,words)
