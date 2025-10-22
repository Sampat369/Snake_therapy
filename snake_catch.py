import tkinter as tk
import keyboard
import time
import mouse
import pyautogui

root = tk.Tk()
root.attributes("-transparentcolor", "magenta")
root.attributes("-topmost", True)
root.overrideredirect(True)
root.geometry("2200x1040")

canvas = tk.Canvas(root, bg='magenta', highlightthickness=0)
canvas.pack(fill="both", expand=True)
matx=[20+10,10]
maty=[10,10]
const=7/1.41
# Circle parameters
r=10
size=2
s=[1,2,4,5,10,20]
step=0
leftr=rightr=True
left=right=False
d=[0]
speed=s[0]
def rep(px,py,step,size,speed):
    #print(px,py,(int(px%20))*20+10,(int(py%20))*20+10)
    
    px,py=(px//20)*20+10,(py//20)*20+10
    if px==matx[0] and py==maty[0]:
       return
    if py==maty[0]:
       if px>matx[0]:
         matx[0]+=speed
         d[0]=0
       elif px<matx[0]:
          matx[0]-=speed
          d[0]=1
    elif px==matx[0] :
       if py>maty[0]:
          maty[0]+=speed
          d[0]=2
       elif py<maty[0]:
          maty[0]-=speed
          d[0]=3
    elif px>=matx[0] :
      matx[0]+=speed
      d[0]=0
    elif px<=matx[0] :
       matx[0]-=speed
       d[0]=1
    #roots
    for i in range(1,size):
       prx,pry,x,y=matx[i-1],maty[i-1],matx[i],maty[i]
       if prx==x:
          if pry==y+speed+20:
             y+=speed
          elif pry==y-20-speed:
             y-=speed
       elif pry==y:
          if prx==speed+20+x:
             x+=speed
          elif prx==-speed-20+x:
             x-=speed
       elif (prx-10)%20==0 and abs(pry-y)==(step+1)*speed:
             if prx-x==20-step*speed:
                x+=speed
             elif x-prx==20-step*speed :
                x-=speed
       elif (pry-10)%20==0 and abs(prx-x)==(step+1)*speed:
             if pry-y==20-step*speed:
                y+=speed
             elif y-pry==20-step*speed :
                y-=speed
       matx[i],maty[i]=x,y
      
st=time.time()
p=0
sp=con=True
timex=timel=time.time()
mean=[]
meanv=0
while True:
    #speed
    #canvas.create_rectangle(1000,1000,700,900,fill="white",outline="white",width=2)
    #canvas.create_text(810,950,text=(size,p,time.time()-timel),fill="black",font=("Arial",20))
    
    if time.time()-timex>60:
       left=True
       timex=time.time()

    #length
    if mouse.is_pressed(button='left') and leftr:
        left=True
        leftr=False
        right=False
    elif not  mouse.is_pressed(button='left'):
       leftr=True
       
    if mouse.is_pressed(button='right') and rightr:
       left=False
       rightr=False
       right=True
    elif not mouse.is_pressed(button='right'):
       rightr=True
       
    
    canvas.delete("all")
    speedq=0
    meanv=1000
    #TOI
    if (matx[0]-10)%20==0 and (maty[0]-10)%20==0: 
      if time.time()-timel>0:
        speedq=20/(time.time()-timel)
      if speedq>100 and speedq<800:
        print(speedq,mean)
        mean.append(speedq)
        if len(mean)==5:
         meanv=sum(mean)/5
         #empty matrix
         mean.clear()
        if meanv<130 and meanv>99 and con:
           p+=1
           if p>4:
            con=False
        
      timel=time.time()
      px,py = pyautogui.position()
      step=0
      if keyboard.is_pressed('s') and sp:
       p+=1
       if p>=6:
         p=0
       sp=False
      elif not keyboard.is_pressed('s') :
       sp=True
      speed=s[p]
      if left:
         left=False
         if size<=500:
           if matx[size-1]==matx[size-2]:
            if maty[size-1]>maty[size-2]:
               matx.append(matx[size-1])
               maty.append(maty[size-1]+20)
            else:
               matx.append(matx[size-1])
               maty.append(maty[size-1]-20)
           else:   
            if matx[size-1]>matx[size-2]:
               matx.append(matx[size-1]+20)
               maty.append(maty[size-1])
            else:   
               matx.append(matx[size-1]-20)
               maty.append(maty[size-1])
           size+=1
      elif right:
         right=False
         if size>2:
            matx.pop()
            maty.pop()
            size-=1
    if keyboard.is_pressed('esc'):
       exit(0)

    #delete
    if False:
     xc=0
     for i in range(2200//20):
      canvas.create_line(xc,0,xc,1000,fill="white",width=1)
      canvas.create_line(0,xc,2000,xc,fill="white",width=1)
      xc+=20
    #delete

    if time.time()-st>0:
       st=time.time()
       rep(px,py,step,size,speed)
       step+=1
    #code
    #canvas.create_rectangle(1000,1000,700,900,fill="white",outline="white",width=2)
    #canvas.create_text(810,950,text=(size,p),fill="black",font=("Arial",20))
    for i in range(size):
       canvas.create_oval(matx[i]-r, maty[i]-r, matx[i]+r, maty[i]+r,fill="red")
       canvas.create_oval(matx[i]-r+5, maty[i]-r+5, matx[i]+r-5 ,maty[i]+r-5,fill="white")
       if i==0:
          
          if d[0]==0:
             xm1,ym1=matx[i]+const,maty[i]+const
             xm2,ym2=matx[i]+const,maty[i]-const
          elif d[0]==1:
             xm1,ym1=matx[i]-const,maty[i]+const
             xm2,ym2=matx[i]-const,maty[i]-const
          elif d[0]==2:
             xm1,ym1=matx[i]+const,maty[i]+const
             xm2,ym2=matx[i]-const,maty[i]+const
          elif d[0]==3:
             xm1,ym1=matx[i]+const,maty[i]-const
             xm2,ym2=matx[i]-const,maty[i]-const
          canvas.create_oval(xm2-2, ym2-2, xm2+2, ym2+2,fill="black")
          canvas.create_oval(xm1-2, ym1-2, xm1+2,ym1+2,fill="black")
    
    

    #print(f"Mouse position: x={x}, y={y}")
    root.update()

# python snake_catch.py























