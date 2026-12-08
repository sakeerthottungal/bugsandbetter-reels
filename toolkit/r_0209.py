import make_reel, shutil
Q1=["Leaving at 6 is not **slacking**.",["It has side looks,",'"half day?" jokes,',"and guilt."],"But staying late to be seen helps nobody.","**Plan. Finish. Leave.**","That's how you build a career, not just **long hours**."]
Q2=["A cancelled 1:1 is not **nothing**.",["It has parked questions,","slow fixes,","and silent doubts."],"But move it. Don't just delete it.","**Book. Show. Listen.**","That's how you lead people, not just **calendars**."]
for i,q in((1,Q1),(2,Q2)):
    print(len(" ".join([q[0],*q[1],*q[2:]]).replace('**','').split()))
    make_reel.render(q,f'reel{i}.mp4',wps=5.5)
    shutil.copy('last.png',f'cover{i}.png')
    make_reel.add_sound(f'reel{i}.mp4',f'reel{i}_snd.mp4')
