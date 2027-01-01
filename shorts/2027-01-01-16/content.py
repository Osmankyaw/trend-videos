import runpy,os
VERTICAL=True
A={q[0] or q[1]:q for q in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)),"../../videos/2027-01-01-16/content.py"))["S"]}
THUMB=("","","")
def cut(q,rank,caps):return (rank,)+q[1:4]+(caps,)+q[5:]
S=[
(None,"America's First Searches of 2027","January 1",(94,200,230),[("What did America Google on the first day of 2027?","What did America Google on the first day of twenty twenty seven?")],("intro",)),
cut(A[5],3,[("A 1980s mall. Florida's Boynton Beach Mall is set to close on January 15, after 41 years.","A nineteen eighties mall. Florida's Boynton Beach Mall is set to close on January fifteenth, after forty one years.")]),
cut(A[4],2,[("PlayStation Plus. Members can claim four games from January 5, led by Ghost of Yotei Legends.","PlayStation Plus. Members can claim four games from January fifth, led by Ghost of Yo tay Legends.")]),
cut(A[1],1,[("And the California storm. It brought flooding, mudslides and a tornado.","And the California storm. It brought flooding, mud slides, and a tornado."),("The Rose Parade was postponed by weather for the first time ever.",None)]),
(None,"Your first search?","Tell us in the comments",(94,200,230),[("What was your first search of the year? Tell us in the comments.",None)],("intro",)),
]
