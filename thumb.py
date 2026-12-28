from make import *
im=bgimg((255,196,61));d=ImageDraw.Draw(im)
d.text((100,130),"WHAT AMERICA",font=f(170,"ExtraBold"),fill=WH);d.text((100,330),"GOOGLED",font=f(290,"ExtraBold"),fill=(255,196,61));d.text((100,690),"2026 TOP 10",font=f(200,"ExtraBold"),fill=WH)
im.resize((1280,720)).save("thumbnail.png")
