import make_reel, shutil
Q1=['A leave request on read is not **planning**.',["It has unbooked flights,","awkward reminders,","and a family waiting."],"But even a clear no **helps**.","**Check. Decide. Reply.**","That's how you manage a team, not just **stall** it."]
Q2=['A working lunch is not a **break**.',["It has cold food,","open laptops,",'and one "quick question."'],"But people need twenty quiet **minutes**.","**Close. Eat. Breathe.**","That's how you protect energy, not just **hours**."]
for i,q in((1,Q1),(2,Q2)):
    print(len(" ".join([q[0],*q[1],*q[2:]]).split()))
    make_reel.render(q,f'reel{i}.mp4',wps=5.5)
    shutil.copy('last.png',f'cover{i}.png')
    make_reel.add_sound(f'reel{i}.mp4',f'reel{i}_snd.mp4')
