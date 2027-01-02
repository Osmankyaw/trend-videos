import runpy,os
VERTICAL=True
A={q[0] or q[1]:q for q in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)),"../../videos/2027-01-02-13/content.py"))["S"]}
THUMB=("","","")
def cut(q,rank,caps):return (rank,)+q[1:4]+(caps,)+q[5:]
S=[
(None,"3 Movies to Watch This Weekend","Trending in the U.S.",(255,150,70),[("Three movies America is talking about this weekend.",None)],("intro",)),
cut(A[3],3,[("Three: Brad Pitt is back as Cliff Booth, with 20.9 million Netflix views in Christmas week.","Three. Brad Pitt is back as Cliff Booth, with twenty point nine million Netflix views in Christmas week.")]),
cut(A[2],2,[("Two: Blade Runner 2049, now on Netflix in the U.S.","Two. Blade Runner twenty forty nine, now on Netflix in the U S."),("It was a box office letdown that won two Oscars.",None)]),
cut(A[1],1,[("One: Jumanji, Open World, with a Christmas opening record.","One. Jumanji, Open World, with a Christmas opening record."),("Audiences liked it far more than critics did.",None)]),
(None,"Which one tonight?","Tell us in the comments",(255,150,70),[("Which one are you watching? Tell us in the comments.",None)],("intro",)),
]
