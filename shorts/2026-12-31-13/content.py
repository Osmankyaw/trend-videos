import runpy,os
VERTICAL=True
A={q[0] or q[1]:q for q in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)),"../../videos/2026-12-31-13/content.py"))["S"]}
THUMB=("","","")
def cut(q,rank,caps):return (rank,)+q[1:4]+(caps,)+q[5:]
S=[
(None,"3 Sports Stories Fans Are Searching","The last days of 2026",(255,140,60),[("Three sports stories fans are searching right now.",None)],("intro",)),
cut(A[3],3,A[3][4]),
cut(A[2],2,A[2][4]),
cut(A[1],1,A[1][4]),
(None,"Who won the trade?","Tell us in the comments",(255,140,60),[("Who won the trade? Tell us in the comments.",None)],("intro",)),
]
