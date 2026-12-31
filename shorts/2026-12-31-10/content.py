import runpy,os
VERTICAL=True
A={q[0] or q[1]:q for q in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)),"../../videos/2026-12-31-10/content.py"))["S"]}
THUMB=("","","")
def cut(q,rank,caps):return (rank,)+q[1:4]+(caps,)+q[5:]
S=[
(None,"This Country Moved Time","Meet Kiribati",(255,150,90),[("This country moved time itself, and now it reaches every new year first.",None)],("intro",)),
cut(A["A country split in two"],None,[("The International Date Line used to cut Kiribati in half.","The International Date Line used to cut Kiri bahss in half."),A["A country split in two"][4][1]]),
cut(A["So it moved the line"],None,A["So it moved the line"][4][:2]),
cut(A["Midnight comes early"],None,[("Now, when midnight strikes on its first island, it is only 5am in New York.","Now, when midnight strikes on its first island, it is only five in the morning in New York.")]),
(None,"Would you celebrate there?","Tell us in the comments",(255,150,90),[("Would you spend New Year's Eve there? Tell us in the comments.",None)],("intro",)),
]
