import runpy,os
VERTICAL=True
A={q[0] or q[1]:q for q in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)),"../../videos/2027-01-02-10/content.py"))["S"]}
THUMB=("","","")
def cut(q,rank,caps):return (rank,)+q[1:4]+(caps,)+q[5:]
S=[
(None,"Ahsoka Season 2 in 30 Seconds","Season 1 spoilers ahead",(120,200,255),[("Ahsoka returns this month. Here is what to remember.","A soka returns this month. Here is what to remember.")],("intro",)),
cut(A["Where we left off"],None,[("Thrawn and Ezra got back. Ahsoka and Sabine are still stranded on Peridea.","Thrawn and Ezra got back. A soka and Sabine are still stranded on Peridia.")]),
cut(A["A role passed on"],None,[("Rory McCann now plays Baylan Skoll, after the death of Ray Stevenson.",None)]),
cut(A["Who is coming back?"],None,[("Hayden Christensen returns as Anakin, and Admiral Ackbar joins the fight.",None)]),
cut(A["When it starts"],None,[("It starts January 20 on Disney Plus, with two episodes.","It starts January twentieth on Disney Plus, with two episodes.")]),
(None,"Will she get home?","Tell us in the comments",(120,200,255),[("Will she find her way home? Tell us in the comments.",None)],("intro",)),
]
