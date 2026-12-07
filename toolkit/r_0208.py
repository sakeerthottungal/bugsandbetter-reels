import make_reel, shutil
Q1=["A surprise review is not **feedback**.",["It has no examples,","no time to fix,","and a rating filed."],"But nobody fixes what they never heard.","**Say it. Early. Often.**","That's how you grow people, not just **grade** them."]
Q2=['"Learn it on your own time" is not **development**.',["It has unpaid evenings,","tired minds,","and quiet resentment."],"But growth needs paid hours.","**Block. Pay. Protect.**","That's how you build skills, not just **demand** them."]
for i,q in((1,Q1),(2,Q2)):
    print(len(" ".join([q[0],*q[1],*q[2:]]).replace('**','').split()))
    make_reel.render(q,f'reel{i}.mp4',wps=5.5)
    shutil.copy('last.png',f'cover{i}.png')
    make_reel.add_sound(f'reel{i}.mp4',f'reel{i}_snd.mp4')
