import make_reel as m, shutil
q1=["Moving the goalposts is not **high standards**.",["It has new rules,","shifting deadlines,","and drained effort."],"But clear targets build trust.","**Define. Agree. Commit.**","That's how you lead, not just **keep people guessing**."]
q2=["Hiding mistakes is not **protecting the team**.",["It has quiet fixes,","bigger messes,","and late surprises."],"But small truths cost less later.","**Admit. Fix. Share.**","That's how you build trust, not just **save face**."]
for q,n in((q1,"reel1.mp4"),(q2,"reel2.mp4")):
    m.render(q,n,wps=5.5)
    shutil.copy("last.png",n.replace("reel","cover").replace(".mp4",".png"))
    m.add_sound(n,n.replace(".mp4","_snd.mp4"))
