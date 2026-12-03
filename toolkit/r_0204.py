import make_reel
Q1=['"We\'re family" is not **culture**.',["It has guilt,","unpaid hours,","and one-way loyalty."],"But families don't send **layoff emails**.","**Pay. Respect. Protect.**","That's how you earn loyalty, not just **demand it**."]
Q2=['"My door\'s open" is not **support**.',["It has busy faces,","rushed answers,","and quiet teams."],"But people remember how you **reacted**.","**Pause. Listen. Act.**","That's how you earn honesty, not just **ask for it**."]
for i,q in((1,Q1),(2,Q2)):
    print(len(" ".join([q[0],*q[1],*q[2:]]).split()))
    make_reel.render(q,f'reel{i}.mp4',wps=5.5)
    import shutil; shutil.copy('last.png',f'cover{i}.png')
    make_reel.add_sound(f'reel{i}.mp4',f'reel{i}_snd.mp4')
