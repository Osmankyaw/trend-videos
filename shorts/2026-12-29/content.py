import runpy,os
VERTICAL=True
A={q[0] or q[1]:q for q in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)),"../../videos/2026-12-29/content.py"))["S"]}
THUMB=("","","")
def cut(q,rank,caps):return (rank,)+q[1:4]+(caps,)+q[5:]
S=[
(None,"Two Movies America Is Searching","One huge, one creepy",(94,214,160),[("Two very different movies are trending in U.S. searches.","Two very different movies are trending in U S searches.")],("intro",)),
cut(A[5],2,[("Number two: Nocturne.",None)]+A[5][4][1:]),
cut(A[2],1,[("Number one: Avengers Doomsday.",None),A[2][4][2]]),
(None,"Which would you watch?","Tell us in the comments",(94,214,160),[("Which one would you watch first? Tell us in the comments.",None)],("intro",)),
]
