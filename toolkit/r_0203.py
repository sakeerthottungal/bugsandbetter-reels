import make_reel as m, shutil
q1=["'Everything is urgent' is not **a strategy**.",["It has random fires,","burnt-out teams,","and no real focus."],"But someone has to choose.","**Choose. Explain. Protect.**","That's how you lead, not just **forward every fire**."]
q2=["Dumping work at 5 PM is not **urgency**.",["It has late nights,","rushed work,","and quiet resentment."],"But planning ahead respects everyone's time.","**Plan. Warn. Respect.**","That's how you manage, not just **pass the pressure**."]
for q,n in((q1,"reel1.mp4"),(q2,"reel2.mp4")):
    m.render(q,n,wps=5.5)
    shutil.copy("last.png",n.replace("reel","cover").replace(".mp4",".png"))
    m.add_sound(n,n.replace(".mp4","_snd.mp4"))
