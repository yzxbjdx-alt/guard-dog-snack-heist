#!/usr/bin/env python3
# Wordless guard-dog snack heist.
import os
from PIL import Image,ImageDraw
W,H=1200,900
im=Image.new("RGB",(W,H),"#f2d8a7");d=ImageDraw.Draw(im,"RGBA")
E=lambda x,y,a,b,f,o=None,w=1:d.ellipse([x-a,y-b,x+a,y+b],fill=f,outline=o,width=w)
R=lambda b,f,r=10,o=None,w=1:d.rounded_rectangle(b,r,fill=f,outline=o,width=w)
P=lambda p,f:d.polygon(p,fill=f);L=lambda p,f,w=4:d.line(p,fill=f,width=w)
A=lambda b,s,e,f,w=5:d.arc(b,s,e,fill=f,width=w)
T,C,B,G,K,N="#d99a4e","#fff3d6","#7a4a26","#8c919b","#232028","#1c2a5c"
def ck(x,y,r=25):
 E(x,y,r,r,"#c48442","#965e2a",3)
 for a,b in[(-.4,-.2),(.3,-.4),(.1,.4)]:E(x+a*r,y+b*r,4,4,"#5a341c")
def kitchen():
 d.rectangle([0,640,W,H],fill="#a86c3a")
 E(475,815,325,80,"#b03e36");E(475,818,265,58,"#d68454");E(165,815,65,24,"#5a6e8c")
 R([35,45,545,215],"#966034",8,"#6e4222",4);R([28,235,205,665],"#bcc6ce",18,"#828e98",4)
 L((195,50,195,210),"#6e4222",4);L((365,50,365,210),"#6e4222",4);L((28,390,205,390),"#828e98",4)
 R([815,55,1145,390],"#16264d",10,"#faf6eb",14)
 for i in range(34):E(842+i*67%280,82+i*43%260,3,3,"#fffad2")
 E(1060,130,45,45,"#faf0be")
 L((980,60,980,385),"#faf6eb",10);L((820,222,1140,222),"#faf6eb",10)
 d.rectangle([615,560,W,625],fill="#eee6d6");d.rectangle([645,625,W,H],fill="#925c32")
def dog():
 for i in range(3):A([150-22*i,470-18*i,360,700],105,205,(255,255,255,150))
 P((330,620,190,540,165,640,300,720),T)
 for x,y,a,b,f in[(462,620,168,195,T),(470,668,95,132,C),(375,802,75,33,T),
  (552,802,73,33,T),(472,340,152,155,T),(555,412,100,68,C),(620,396,35,29,K)]:E(x,y,a,b,f)
 P((345,235,255,330,300,490,390,430),B)
 A([480,390,620,490],15,125,B,6)
 P((520,455,575,455,565,540,530,540),"#f0788c")
 for x,y in[(445,290),(535,282)]:
  E(x,y,34,40,"#fff");E(x+18,y,14,16,K);E(x+20,y-7,5,5,"#fff")
 P((345,252,425,148,565,158,612,242),N);P((555,222,705,252,695,284,565,262),"#121c42")
 E(501,195,23,23,"#f5c442")
 L((555,565,725,495),T,58);E(728,497,38,35,T)
def loot():
 j=Image.new("RGBA",(250,300),(0,0,0,0));q=ImageDraw.Draw(j)
 q.rounded_rectangle([35,55,215,290],28,fill=(190,225,240,150),outline="#78aac8",width=6)
 for x,y in[(85,125),(155,115),(105,205),(160,240)]:
  q.ellipse([x-30,y-30,x+30,y+30],fill="#c48442",outline="#965e2a",width=3)
 q.ellipse([30,28,220,78],fill="#c85a46",outline="#963c2d",width=5)
 r=j.rotate(-38,expand=True);im.paste(r,(605,295),r)
 for x,y,s in[(820,455,26),(855,505,24),(830,552,22)]:ck(x,y,s)
 P((735,620,760,500,815,465,875,500,895,620),"#a88050")
 E(815,474,40,26,"#967042");ck(800,462);ck(845,478,22)
 for i in range(7):E(690+i*61%380,598+i*13%18,4,3,"#c48442")
def raccoon():
 for i in range(5):E(1074+16*i,614-42*i,39,29,G if i%2 else"#5f646e")
 for x,y,a,b,f in[(962,518,88,102,G),(965,548,50,62,"#d7dae0"),(920,602,40,23,"#5f646e"),
  (1015,602,40,23,"#5f646e"),(962,380,98,95,"#a5aab4"),(965,429,37,31,"#e6e8ee"),
  (966,415,16,13,K)]:E(x,y,a,b,f)
 P((890,330,905,255,955,310),G);P((985,305,1035,250,1045,335),G)
 P((865,350,930,320,1000,320,1060,355,1010,405,915,405),K)
 for x in(925,995):E(x,365,17,20,"#fff");E(x-1,365,10,13,K);E(x-1,359,4,4,"#fff")
 A([935,415,1000,462],15,140,K);L((895,500,845,480),G,34)
 E(845,480,23,22,"#5f646e");ck(845,452,24)
 P((1065,600,1120,545,1175,600),"#facd46")
def validate(p="/output/entry.png"):
 v=Image.open(p);v.verify();v=Image.open(p)
 assert v.format=="PNG" and v.size==(W,H)
 print("valid PNG",v.size)
kitchen();dog();loot();raccoon()
os.makedirs("/output",exist_ok=True);im.save("/output/entry.png");validate()
