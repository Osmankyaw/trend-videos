import runpy,os
VERTICAL=True
A={q[0] or q[1]:q for q in runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)),"../../videos/2027-01-01-10/content.py"))["S"]}
THUMB=("","","")
def cut(q,rank,caps):return (rank,)+q[1:4]+(caps,)+q[5:]
S=[
(None,"Run a Red Light, Walk a Dog","Mexico City's unusual penalty",(94,214,160),[("In Mexico City, a traffic violation can end with you walking a rescue dog.",None)],("intro",)),
cut(A["No ordinary fine"],None,[("Cameras take points instead of money. Each car starts with ten.",None)]),
cut(A["Earning them back"],None,[("Repeat offenders can owe community service, and one option has four legs and a tail.",None)]),
cut(A["Meet the dogs"],None,[("The city's animal police shelter houses about 500 dogs, many rescued from abuse.","The city's animal police shelter houses about five hundred dogs, many rescued from abuse.")]),
cut(A["What you actually do"],None,[("Staff choose calm dogs for the job, and some helpers can even adopt one.",None)]),
(None,"Fine or dog walk?","Tell us in the comments",(94,214,160),[("Would you rather pay a fine or walk a dog?",None)],("intro",)),
]
