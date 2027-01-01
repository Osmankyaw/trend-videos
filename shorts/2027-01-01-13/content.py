import runpy,os
VERTICAL=True
A={q[0] or q[1]:q for q in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)),"../../videos/2027-01-01-13/content.py"))["S"]}
THUMB=("","","")
def cut(q,rank,caps):return (rank,)+q[1:4]+(caps,)+q[5:]
S=[
(None,"4 Huge Movies Coming in 2027","Mark your calendar",(255,196,61),[("Four huge movies are coming in 2027. Save these dates.","Four huge movies are coming in twenty twenty seven. Save these dates.")],("intro",)),
cut(A[1],None,[
 ("The Legend of Zelda opens on April 30.","The Legend of Zelda opens on April thirtieth."),
 ("Shrek 5 follows on June 30.","Shrek five follows on June thirtieth."),
 ("Superman returns in Man of Tomorrow on July 9.","Superman returns in Man of Tomorrow on July ninth."),
 ("And Avengers: Secret Wars arrives on December 17.","And Avengers Secret Wars arrives on December seventeenth.")]),
(None,"Which one is yours?","Tell us in the comments",(255,196,61),[("Which one will you see first? Tell us in the comments.",None)],("intro",)),
]
