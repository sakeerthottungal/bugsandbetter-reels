import make_reel, shutil
q1=["Finding out in the hallway is not **communication**.",["It has rumors,","half answers,","and a team guessing."],"But people can handle bad news.","**Tell. Explain. Ask.**","That's how you build trust, not just **announce changes**."]
q2=["Free pizza on Friday is not **appreciation**.",["It has paper plates,","a team meeting,","and the same salary."],"But a thank-you should be specific.","**Notice. Name. Reward.**","That's how you thank people, not just **feed them**."]
for i,(q,slot) in enumerate(((q1,"am"),(q2,"pm")),1):
    make_reel.render(q,f"reel{i}.mp4",wps=5.5)
    shutil.copy("last.png",f"cover{i}.png")
    make_reel.add_sound(f"reel{i}.mp4",f"reel{i}_snd.mp4")
    shutil.copy(f"reel{i}_snd.mp4",f"../reels/typing_reel_20261212_{slot}_snd.mp4")
    shutil.copy(f"cover{i}.png",f"../reels/cover_20261212_{slot}.png")
