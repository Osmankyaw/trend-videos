import runpy,os
VERTICAL=True
A={q[0] or q[1]:q for q in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)),"../../videos/2026-12-30/content.py"))["S"]}
THUMB=("","","")
def cut(q,rank,caps):return (rank,)+q[1:4]+(caps,)+q[5:]
S=[
(None,"3 Stories America Searched","December 30, 2026",(94,214,190),[("Three stories trended in U.S. searches on December 30.","Three stories trended in U S searches on December thirtieth.")],("intro",)),
cut(A[3],3,A[3][4][:2]),
cut(A[2],2,[A[2][4][0],A[2][4][1],("It is the heaviest in 56 years. By December 30, local media had reported at least 28 deaths.","It is the heaviest in fifty six years. By December thirtieth, local media had reported at least twenty eight deaths.")]),
cut(A[1],1,A[1][4][:2]),
(None,"Your favorite Eastwood film?","Tell us in the comments",(94,214,190),[("What is your favorite Clint Eastwood film? Tell us in the comments.",None)],("intro",)),
]
