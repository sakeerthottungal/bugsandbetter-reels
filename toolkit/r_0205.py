import make_reel, shutil
Q1=['"Can we talk?" is not a **heads-up**.',["It has racing hearts,","replayed mistakes,","and lost sleep."],"But one more line would **fix it**.","**Name. Reassure. Schedule.**","That's how you give notice, not just **dread**."]
Q2=['A day-off call is not **teamwork**.',["It has half rest,","tense families,","and silent resentment."],"But most of it can **wait**.","**Check. Note. Wait.**","That's how you respect time, not just **take it**."]
for i,q in((1,Q1),(2,Q2)):
    print(len(" ".join([q[0],*q[1],*q[2:]]).split()))
    make_reel.render(q,f'reel{i}.mp4',wps=5.5)
    shutil.copy('last.png',f'cover{i}.png')
    make_reel.add_sound(f'reel{i}.mp4',f'reel{i}_snd.mp4')
