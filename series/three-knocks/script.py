"""THREE KNOCKS - six-part vertical drama. Everything on screen and in the ears is defined here.
line: (who, english, turkish[, {fx, speed, gap, say}])   shot: sh(bg, chars, lines, **options)"""
def sh(bg,ch=(),ln=(),**k): return dict(bg=bg,ch=list(ch),lines=[(*l,{}) if len(l)==3 else l for l in ln],**k)
def c(who,look="",x=.5,y=.42,s=1.35,turn=0,mood="calm",**k): return dict(who=who,look=look,x=x,y=y,s=s,turn=turn,mood=mood,**k)
R={"fx":"radio"}
EPS=[
dict(title="Two Seats",tr="İki Koltuk",shots=[
 sh("corridor",[c("clark","suit",mood="fear",turn=.35)],[
  ("computer","Warning. Core breach. Four minutes to failure.","Uyarı. Çekirdek ihlali. Çöküşe dört dakika.",R),
  ("clark","Evelyn. Open your eyes. Look at me!","Evelyn. Aç gözlerini. Bana bak!")],pre=.5,music="tense",sfx=[(0,"boom"),(.2,"alarm")],shake=1),
 sh("corridor",[c("evelyn","suit",mood="weak",turn=-.4,tilt=.16)],[
  ("evelyn","Clark... I can't breathe.","Clark... Nefes alamıyorum.",{"speed":.85})],music="tense"),
 sh("corridor",[c("mara","suit",mood="fear",x=.36,turn=.6,s=1.1,y=.44),c("clark","suit",mood="stern",x=.76,y=.4,s=1.15,turn=-.6)],[
  ("mara","There's one pod left. Clark, it only has two seats.","Tek bir kapsül kaldı. Clark, sadece iki koltuğu var."),
  ("clark","I know. I designed it.","Biliyorum. Onu ben tasarladım.",{"speed":.9,"pause":.7})],music="tense",shake=.5),
 sh("podinside",[c("clark","suit",mood="soft",x=.5,y=.36,s=.95)],[
  ("clark","Three knocks, Evelyn. Like every night. It means I'm home.","Üç vuruş, Evelyn. Her gece olduğu gibi. Evdeyim demek.",{"speed":.92}),
  ("mara","You're right behind us, Clark... aren't you?","Sen de hemen arkamızdasın Clark... değil mi?")],music="sad",post=.9),
 sh("handle",[],[
  ("computer","Automatic release offline. Manual release only. Exterior only.","Otomatik ayrılma devre dışı. Yalnızca elle. Yalnızca dışarıdan.",R)],music="tense",sfx=[(3.6,"sizzle")],post=1.3,label=1),
 sh("podinside",[c("clark","suit",mood="soft",x=.5,y=.36,s=.95,knock=1)],[],dur=4.2,music="sad",sfx=[(.9,"knock"),(1.5,"knock"),(2.1,"knock")]),
 sh("space",[],[],dur=5.6,mode="explode",music="sad",sfx=[(.3,"whoosh"),(2.6,"boom")]),
 sh("control",[c("adrian","suit",duty=1,mood="cold",turn=.25)],[
  ("adrian","The crew is lost. And the man responsible is Clark Hale.","Mürettebatı kaybettik. Sorumlusu da Clark Hale."),
  ("tech","Director Cole? We're still getting a signal. Someone's alive up there.","Direktör Cole? Hâlâ sinyal alıyoruz. Yukarıda biri yaşıyor."),
  ("adrian","No. There isn't.","Hayır. Kimse yok.",{"speed":.82,"pause":.8})],music="dark",sfx=[(-.9,"hit")],post=1.4),
]),
dict(title="The Most Hated Man in America",tr="Amerika'nın En Nefret Edilen Adamı",shots=[
 sh("wreck",[c("clark","beard",mood="tired",turn=-.25)],[
  ("clark","Day one thousand, four hundred and sixty-one.","Gün bin dört yüz altmış bir.",{"speed":.85}),
  ("clark","It took me four years to build one more seat.","Bir koltuk daha yapmam dört yılımı aldı.",{"speed":.9})],music="dark",pre=1),
 sh("space",[],[],dur=4.4,mode="reentry",music="dark",sfx=[(.2,"whoosh"),(1.4,"boom")]),
 sh("city",[],[
  ("anchor","Four years ago today, Clark Hale sabotaged Meridian Station. Nineteen people died.","Dört yıl önce bugün Clark Hale, Meridian İstasyonu'nu sabote etti. On dokuz kişi öldü.",{"fx":"pa"})],screen="traitor",rain=1,music="dark",pre=.7),
 sh("cityblur",[c("clark","coat",mood="hurt",turn=.2)],[
  ("clark","They think it was me.","Benim yaptığımı sanıyorlar.",{"speed":.85})],rain=1,music="sad",post=.9),
 sh("memorial",[],[
  ("vendor","Hey, buddy. Don't stand by that one. That's Hale's. People come here to spit on it.","Hey, dostum. Onun yanında durma. O Hale'inki. İnsanlar buraya ona tükürmeye geliyor."),
  ("clark","And the statue?","Peki ya heykel?",{"pause":.4}),
  ("vendor","That's Adrian Cole! He's the hero who brought the survivors home.","O Adrian Cole! Kurtulanları eve getiren kahraman.")],rain=1,music="sad"),
 sh("city",[],[
  ("anchor","And tonight, a happier story. Adrian Cole celebrates his engagement... to Evelyn Hale.","Ve bu gece daha mutlu bir haber. Adrian Cole nişanlanıyor... Evelyn Hale ile.",{"fx":"pa"})],screen="couple",rain=1,music="dark"),
 sh("cityblur",[c("clark","coat",mood="hurt",turn=-.15,s=1.7,y=.45)],[("clark","Evelyn.","Evelyn.",{"speed":.85})],rain=1,music="sad",pre=1.2,post=1,sfx=[(0,"thunder")]),
 sh("gate",[c("guard","suit",mood="cold",x=.3,y=.43,s=1.05,turn=.6),c("clark","coat",mood="stern",x=.75,y=.4,s=1.15,turn=-.6)],[
  ("guard","Private party. Name?","Özel davet. İsim?"),
  ("clark","Hale. Clark Hale.","Hale. Clark Hale.",{"speed":.85,"pause":.7})],rain=1,music="dark",sfx=[(-1.2,"hit")],post=1.5),
]),
dict(title="The Uninvited",tr="Davetsiz",shots=[
 sh("ballroom",[c("adrian","tux",mood="smile",turn=.2)],[
  ("adrian","Four years ago, I lost a crew. And in all that darkness, I found Evelyn.","Dört yıl önce bir mürettebat kaybettim. Ve onca karanlığın içinde Evelyn'i buldum.")],music="waltz",pre=.7),
 sh("ballroom",[c("evelyn","gown",mood="fear",turn=-.3)],[
  ("evelyn","That knock...","O vuruş...",{"speed":.8,"pause":2.4})],sfx=[(.5,"knock"),(1.1,"knock"),(1.7,"knock")],music="none",post=.7),
 sh("doorway",[],[("clark","Hello, Evelyn.","Merhaba, Evelyn.",{"speed":.9})],music="sad",pre=1.6,post=1,sfx=[(.2,"door")]),
 sh("ballroom",[c("mara","gown",mood="angry",turn=.4)],[
  ("mara","I saw you! You sealed that hatch, and you walked away!","Seni gördüm! O kapağı mühürledin ve çekip gittin!")],music="tense"),
 sh("ballroom",[c("clark","coat",mood="hurt",turn=-.35)],[
  ("clark","Is that what you saw, Mara?","Gördüğün bu muydu, Mara?",{"speed":.88}),
  ("mara","It's what I swore. Under oath.","Yemin ettiğim bu. Mahkemede.")],music="tense"),
 sh("ballroom",[c("clark","coat",mood="stern",x=.26,y=.41,s=1.12,turn=.65),c("adrian","tux",mood="cold",x=.77,y=.4,s=1.12,turn=-.65)],[
  ("clark","You heard my signal, Adrian.","Sinyalimi duydun, Adrian.",{"speed":.9}),
  ("adrian","I don't know what you're talking about. Security!","Neden bahsettiğini bilmiyorum. Güvenlik!",{"pause":.6})],music="dark"),
 sh("ballroom",[c("evelyn","gown",mood="cry",turn=-.25,s=1.5)],[
  ("evelyn","Just tell me why you did it.","Bana sadece neden yaptığını söyle.",{"speed":.88})],music="sad",post=.8),
 sh("ballroom",[c("clark","coat",mood="hurt",turn=.2,s=1.6,y=.44)],[
  ("clark","You asked me why. You never asked how I survived.","Bana nedenini sordun. Nasıl hayatta kaldığımı hiç sormadın.",{"speed":.86})],music="sad",pre=1.2,post=.8),
 sh("ring",[],[],dur=3.4,music="sad",sfx=[(.8,"ring")]),
 sh("limo",[c("eleanor","coat",mood="soft",turn=.3)],[
  ("eleanor","They told me there was no signal. Four years, I believed them.","Sinyal yok dediler. Dört yıl boyunca onlara inandım.",{"speed":.93}),
  ("eleanor","Let them hate Clark Hale. Tomorrow, they meet Clark Vance.","Clark Hale'den nefret etsinler. Yarın Clark Vance ile tanışacaklar.",{"speed":.93,"pause":.6})],rain=1,music="hero",sfx=[(-1.1,"hit")],post=1.5),
]),
dict(title="The Name He Hid",tr="Sakladığı İsim",shots=[
 sh("tower",[],[
  ("eleanor","Vance Aerospace built half the ships in the sky. And you told your wife you fixed engines.","Gökyüzündeki gemilerin yarısını Vance Aerospace yaptı. Sen karına motor tamircisiyim dedin.")],music="hero",pre=.6),
 sh("office",[c("clark","shirt",mood="soft",turn=.3)],[
  ("clark","I wanted one thing in my life that the name didn't buy.","Hayatımda bu ismin satın almadığı tek bir şey olsun istedim.",{"speed":.92})],music="sad"),
 sh("office",[c("eleanor","suit",mood="stern",x=.27,y=.43,s=1.08,turn=.6),c("clark","shirt",mood="stern",x=.77,y=.39,s=1.12,turn=-.6)],[
  ("eleanor","Then let me send her the proof.","O zaman kanıtı ona göndereyim."),
  ("clark","No. If she needs proof to believe me, it's already over.","Hayır. Bana inanmak için kanıta ihtiyacı varsa, zaten bitmiştir.",{"speed":.9,"pause":.5})],music="sad",post=.9),
 sh("apartment",[c("evelyn","sweater",mood="sad",x=.3,y=.43,s=1.1,turn=.55),c("mara","sweater",mood="sad",x=.76,y=.42,s=1.08,turn=-.55)],[
  ("evelyn","Did you see his hand, Mara?","Elini gördün mü, Mara?"),
  ("mara","Burned. Right across the palm. Like he'd held on to something.","Yanmıştı. Avucunun tam ortasından. Sanki bir şeye tutunmuş gibi.")],music="dark"),
 sh("apartment",[c("evelyn","sweater",mood="fear",turn=.15,s=1.55,y=.44)],[
  ("evelyn","What do you hold on to... when you're running away?","Kaçarken... insan neye tutunur ki?",{"speed":.86})],music="dark",post=1.1),
 sh("tv",[],[
  ("anchor","Breaking news. Vance Aerospace has named its lost heir. Clark Hale... is Clark Vance.","Son dakika. Vance Aerospace kayıp varisini açıkladı. Clark Hale... aslında Clark Vance.",{"fx":"pa"})],music="tense",sfx=[(0,"hit")]),
 sh("apartment",[c("mara","sweater",mood="fear",turn=-.2)],[
  ("mara","The pod. He told me he designed it. I thought he was in shock.","Kapsül. Onu kendisinin tasarladığını söylemişti. Şoktadır sandım.")],music="tense"),
 sh("car",[c("adrian","suit",mood="cold",turn=-.3)],[
  ("adrian","Get that pod out of the museum. Tonight. Melt it down.","O kapsülü müzeden çıkarın. Bu gece. Eritin gitsin.",{"speed":.9})],music="dark",sfx=[(-1,"hit")],post=1.4),
]),
dict(title="Exterior Only",tr="Yalnızca Dışarıdan",shots=[
 sh("museum",[],[
  ("mara","Adrian wants it gone by morning. Why?","Adrian sabaha kadar yok edilmesini istiyor. Neden?"),
  ("evelyn","Because it remembers.","Çünkü o hatırlıyor.",{"speed":.85})],music="dark",pre=.8),
 sh("handle",[],[
  ("evelyn","Manual release. Exterior only.","Elle ayrılma. Yalnızca dışarıdan.",{"speed":.8})],cold=1,label=1,music="dark",pre=1,post=.8,sfx=[(-.8,"heart")]),
 sh("museumblur",[c("evelyn","jacket",mood="cry",turn=.3)],[
  ("evelyn","Somebody had to stay outside.","Birinin dışarıda kalması gerekiyordu.",{"speed":.85})],music="sad"),
 sh("museumblur",[c("mara","jacket",mood="cry",turn=-.3,s=1.5)],[
  ("mara","He didn't lock us in. He let us go.","Bizi içeri kilitlemedi. Bizi kurtardı.",{"speed":.86})],music="sad",post=.7),
 sh("handle",[],[],dur=4.2,cold=1,palm=1,music="sad",sfx=[(1.6,"heart"),(2.6,"heart")]),
 sh("recorder",[],[
  ("clark","Meridian to control. The pod is clear. They're alive. I'm still here. Please respond.","Meridian'dan kontrole. Kapsül ayrıldı. Yaşıyorlar. Ben hâlâ buradayım. Lütfen cevap verin.",R),
  ("adrian","Cut the channel. Nobody hears this.","Kanalı kesin. Bunu kimse duymayacak.",{"fx":"radio","pause":.8})],music="none",pre=.9,post=1.2,sfx=[(.1,"static")]),
 sh("museumblur",[c("evelyn","jacket",mood="cry",turn=0,s=1.7,y=.46)],[
  ("evelyn","He came back to me... and I asked him why he did it.","Bana geri döndü... ve ben ona neden yaptığını sordum.",{"speed":.82})],music="sad",post=1),
 sh("museumblur",[c("adrian","suit",mood="cold",turn=.3,under=1)],[
  ("adrian","You should have left it alone, Evelyn. Nobody was supposed to come back.","Bunu kurcalamamalıydın Evelyn. Kimsenin geri dönmemesi gerekiyordu.",{"speed":.9})],music="dark",sfx=[(0,"hit")]),
 sh("phone",[],[
  ("mara","Say that again, Adrian. Two million people are watching.","Bir daha söyle Adrian. İki milyon kişi izliyor.",{"speed":.93})],music="tense",sfx=[(-1.1,"hit")],pre=.6,post=1.5),
]),
dict(title="Three Knocks",tr="Üç Vuruş",shots=[
 sh("city",[],[
  ("anchor","Adrian Cole was arrested this morning. Clark Vance has been cleared of everything.","Adrian Cole bu sabah tutuklandı. Clark Vance tüm suçlamalardan aklandı.",{"fx":"pa"})],screen="cleared",music="hero",pre=.6),
 sh("memorial",[],[
  ("vendor","Funny. Yesterday they spat on it. Today they bring flowers.","Tuhaf. Dün üstüne tükürüyorlardı. Bugün çiçek getiriyorlar.",{"speed":.95})],flowers=1,music="sad",post=.7),
 sh("hangardoor",[],[],dur=4.6,music="none",sfx=[(1,"knock"),(1.6,"knock"),(2.2,"knock"),(3.5,"door")]),
 sh("hangar",[c("evelyn","jacket",mood="cry",x=.28,y=.43,s=1.08,turn=.6),c("clark","shirt",mood="soft",x=.77,y=.39,s=1.14,turn=-.6)],[
  ("evelyn","Three knocks. It means I'm home.","Üç vuruş. Evdeyim demek.",{"speed":.88}),
  ("clark","It used to.","Eskiden öyleydi.",{"speed":.9,"pause":.8})],music="sad",post=.7),
 sh("hangar",[c("mara","jacket",mood="cry",turn=.3)],[
  ("mara","I told the whole world you walked away. I'm so sorry.","Bütün dünyaya senin çekip gittiğini söyledim. Çok özür dilerim.",{"speed":.92})],music="sad"),
 sh("hangar",[c("clark","shirt",mood="hurt",turn=-.25)],[
  ("clark","You buried me. I understand that. But then I stood in front of you, alive. And you still believed him.","Beni gömdünüz. Bunu anlıyorum. Ama sonra karşınızda durdum, hayattaydım. Ve siz yine ona inandınız.",{"speed":.88})],music="sad",post=.7),
 sh("hangar",[c("evelyn","jacket",mood="cry",turn=.15,s=1.6,y=.45)],[
  ("evelyn","If you could go back... would you still save us?","Geri dönebilseydin... bizi yine kurtarır mıydın?",{"speed":.85})],music="sad",post=.5),
 sh("hangar",[c("clark","shirt",mood="soft",turn=-.1,s=1.65,y=.45)],[
  ("clark","Every time. But there were only ever two seats, Evelyn.","Her seferinde. Ama orada hep sadece iki koltuk vardı, Evelyn.",{"speed":.84})],music="sad",pre=.9,post=1.3),
 sh("walkaway",[],[],dur=6.2,music="hero"),
 sh("ring",[],[],dur=3.4,hand=1,music="sad"),
 sh("launch",[],[
  ("eleanor","The new lifeboats are ready. Any changes?","Yeni kapsüller hazır. Bir değişiklik var mı?",R),
  ("clark","Just one. Put the release on the inside.","Sadece bir tane. Ayrılma kolunu içeriye koyun.",{"fx":"radio","speed":.88,"pause":.5})],music="hero",pre=1,post=3),
]),
]
