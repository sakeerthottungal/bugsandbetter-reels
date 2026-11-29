import make_reel as m, shutil
q1=["Defensiveness is not **confidence**.",["It has quick comebacks,","crossed arms,","and missed lessons."],"But the point you guard might be wrong.","**Pause. Listen. Ask.**","That's how you grow, not just **win the moment**."]
q2=["CC'ing the boss is not **communication**.",["It has quiet threats,","defensive replies,","and colder teammates."],"But one direct chat fixes more.","**Talk. Clarify. Resolve.**","That's how you solve problems, not just **escalate them**."]
for q,n in((q1,"reel1.mp4"),(q2,"reel2.mp4")):
    m.render(q,n,wps=5.5)
    shutil.copy("last.png",n.replace("reel","cover").replace(".mp4",".png"))
    m.add_sound(n,n.replace(".mp4","_snd.mp4"))
