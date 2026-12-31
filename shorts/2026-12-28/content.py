import runpy,os
VERTICAL=True
A={q[0] or q[1]:q for q in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)),"../../videos/2026-12-28/content.py"))["S"]}
THUMB=("","","")
def cut(q,rank,caps):return (rank,)+q[1:4]+(caps,)+q[5:]
S=[
(None,"America's Top 3 Searches of 2026","From Google's Year in Search",(255,196,61),[("These three searches trended hardest in America in 2026.","These three searches trended hardest in America in twenty twenty six.")],("intro",)),
cut(A[3],3,A[3][4][:2]),
cut(A[2],2,A[2][4][:2]),
cut(A[1],1,A[1][4]),
(None,"Did you guess number one?","Tell us in the comments",(255,196,61),[("Did you guess number one? Tell us in the comments.",None)],("intro",)),
]
