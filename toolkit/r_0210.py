import make_reel, shutil
q1=["\"We're hiring soon\" is not **a plan**.",["It has two jobs,","one salary,","and no end date."],"But tired people can't run on \"soon.\"","**Date it. Split it. Pay it.**","That's how you keep people, not just **cover gaps**."]
q2=["\"You're so good at it\" is not **a reward**.",["It has extra files,","longer days,","and the same pay."],"But reliable people get tired too.","**Notice. Share. Reward.**","That's how you grow talent, not just **use it**."]
for i,(q,slot) in enumerate(((q1,"am"),(q2,"pm")),1):
    make_reel.render(q,f"reel{i}.mp4",wps=5.5)
    shutil.copy("last.png",f"cover{i}.png")
    make_reel.add_sound(f"reel{i}.mp4",f"reel{i}_snd.mp4")
    shutil.copy(f"reel{i}_snd.mp4",f"../reels/typing_reel_20261210_{slot}_snd.mp4")
    shutil.copy(f"cover{i}.png",f"../reels/cover_20261210_{slot}.png")
