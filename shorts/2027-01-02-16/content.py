import runpy,os
VERTICAL=True
A={q[0] or q[1]:q for q in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)),"../../videos/2027-01-02-16/content.py"))["S"]}
THUMB=("","","")
def cut(q,rank,caps):return (rank,)+q[1:4]+(caps,)+q[5:]
S=[
(None,"Porzingis vs. the Warriors","Two sides of one story",(255,120,120),[("An NBA team and its former player are arguing in public.","An N B A team and its former player are arguing in public.")],("intro",)),
cut(A[1],None,[("Kristaps Porzingis signed a 40 million dollar deal with Golden State.","Kristaps Porzingis signed a forty million dollar deal with Golden State."),("He never played under it, and this week he was traded.",None)]),
(None,"What each side says","January 1, 2027",(255,196,61),[("General manager Mike Dunleavy called the no-show a lowbrow move.",None),("The player says he wanted to play, but had to put his health first.","The player says he wanted to play, but had to put his health first.")],
 ("facts",["Warriors: a \"lowbrow move\"","Porzingis: that is not fair","He says his health came first"])),
(None,"Whose side are you on?","Tell us in the comments",(255,120,120),[("Team or player? Tell us in the comments.",None)],("intro",)),
]
