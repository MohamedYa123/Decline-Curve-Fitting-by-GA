#Mohamed Yasser

import random
import math
import keyboard
import sys
import os
from matplotlib import pyplot as plt
import pandas as pd
import pyperclip
import time
import numpy as np
from scipy import stats
Gradients=[]
OUTLIERLIMIT=2 #THIS LIMIT IS USED TO IGNORE OUTLIER POINTS IF IT'S ERROR IS MORE THAN OUTLIERLIMIT*MEAN_ERROR
GRADIENTFACTOR=0.3
ZONESOFDECLINES=1#DEFAULT is 2
NeglectCol=2
ZonesCap=ZONESOFDECLINES*3
print("Scimitar Data science team")
print("Hi, I'm here to help you with Finding best paramaters for Decline curver\nplease follow the upcoming instructions:")
time.sleep(1)
listr=[]
maxq=0#float(np.max(reallist))
additionalmse=[0]
#import ctypes
#import subprocess
# Clear the screen (Windows)
def clear_screen():
    sys.stdout.write('\033[2J')  # Clear the screen
    sys.stdout.write('\033[H')   # Move the cursor to the top-left
    sys.stdout.flush()
    os.system('cls')

def is_interactive():
    # If we're inside an interactive Python environment (REPL or IPython)
    return hasattr(sys, 'ps1')
errmode=0
def calculatesinglepoint(dayindex,a,b,qi):
  #print(b)
 # print(a,b,qi,dayindex)
 # dayindex-=1

  #return stats.gamma.pdf(dayindex,a,b,qi)
  #try:
   if b>0.01:
     return qi/((1+b*a*dayindex)**(1/b))
   return qi*np.exp(-1*a*dayindex)

  #except:
  #   while(True):
  #     print(b,a,qi,dayindex)
def calculatearea(startday,endday,a,b,qi,setindex):
    global listr
    if(setindex>0):
       listr+=calculatesinglepoint(Days-1,a,b,qi)
    else:
       listr=calculatesinglepoint(Days-1,a,b,qi)
    return
    indxday=startday
    i=0
    while (indxday<endday):
       #print(i)
       if(setindex==1):
          listr[i]=0
       listr[i]+=calculatesinglepoint(indxday,a,b,qi)
       i+=1
       indxday+=1
def calccertainZone(s,startday,endday,indexofzone):
     for i in range(ZONESOFDECLINES):
       a=s[0+3*i]
       b=s[1+3*i]
       qi=s[2+3*i]
       if i==indexofzone:
         calculatearea(startday,endday,a,b,qi,0)
def calculateareafromsolution(s,startday,endday):
   # print(s,"1")
    additionalmse[0]*=0
    twentypercent=int(0.7*len(listr))
    for i in range(ZONESOFDECLINES):
       a=s[0+3*i]
       b=s[1+3*i]
       qi=s[2+3*i]
       calculatearea(startday,endday,a,b,qi,i)
       if i==0:
         additionalmse[0]+=np.mean(listr[twentypercent:])
    #a1=s[0]
    #b1=s[1]
    #qi1=s[2]
    #a2=s[3]
    #b2=s[4]
    #qi2=s[5]
    #calculatearea(startday,endday,a1,b1,qi1,1)
    #calculatearea(startday,endday,a2,b2,qi2,0)
def calccumoiluntileconomiclimitfromsolution(s,endday):

      dayindex=endday
      predday=2
      cumoil=0
      while dayindex<endday+365*10 and predday>1:
            predday=0
            for i in range(ZONESOFDECLINES):
               a=s[0+3*i]
               b=s[1+3*i]
               qi=s[2+3*i]
               #if(i>0):
               predday+=calculatesinglepoint(dayindex-1,a,b,qi)
            cumoil+=predday
            dayindex+=1
      return cumoil,dayindex
              # else:
                #  predday+=calculatesinglepoint(dayindex-1,a,b,qi)
def calcainglepointerr(actual,predicted,factor,Grads):
    if(errmode==0):
        return ((actual-predicted)/np.maximum(actual,1))**2*factor*Grads
    elif errmode==1:
        return ((actual-predicted))**2*factor*Grads
    elif errmode==2:
         return (((actual-predicted))**2)**0.5*factor*Grads
def calctwolistserror(reallist,predictedlist,neglections,Grads):
    errk=calcainglepointerr(reallist,predictedlist,neglections,Grads)
    #errk[0]*=100
    mse=float(np.sum(errk))
    if(errmode==1):
         mse/=np.sum(neglections)
    return mse
    mse=0
    i=0
   # if(predictedlist[0]<reallist[0]*0.7):
   #    mse+=1000000000000000
    #print
    while (i<len(reallist)):
      # print(i)
       ms=calcainglepointerr(reallist[i],predictedlist[i],neglections[i])
       if i==0 and reallist[i]==maxq:
         ms*=100
       mse+=ms
      # print(ms)
       i+=1
   # print(len(reallist))
    if(errmode==1):
         mse/=len(reallist)
    return mse
#user input parameters
FileLocation=input("Enter File location (Excel File): ").replace('"','')#""
coltouse='b'#input("which col contains the production data?: ")
sheetname_=input("Enter Sheet name (leave empty to use first sheet):")
errmode=int(input("Chose Error mode 0 [Same used in excel], 1 [mse], 2 [absolute E]: "))
RemoveOutliers=str(input("do you want to remove outlier?(y,n): "))
if errmode!=1 and RemoveOutliers=='y':
   print("Warning, it's adviced to select mse when enabling removing outliers")
   print(". . .")
gv=0
while (OUTLIERLIMIT<=1 or gv==0) and RemoveOutliers=='y':
   try:
      OUTLIERLIMIT_s=str(input(f"Enter value for [Outlier limit] (leave empty for default value of {OUTLIERLIMIT}):"))
      if OUTLIERLIMIT_s != '':
         OUTLIERLIMIT=float(OUTLIERLIMIT_s)
         if(OUTLIERLIMIT<=1):
            print("Outlier limit must be greater than 1 other wise all points will be ignored !")
   except Exception as ex:
      print(ex)
      gv=-1
   gv+=1
PERIODOFOUTLIERS=50
if RemoveOutliers=='y':
   PERIODOFOUTLIERS_s=str(input("Enter value for outlier check itirations (leave empty for default value of 50):"))
   if(PERIODOFOUTLIERS_s!=''):
      PERIODOFOUTLIERS=int(PERIODOFOUTLIERS_s)
      if PERIODOFOUTLIERS<1:
         PERIODOFOUTLIERS=1


#load Data
#now it is time for the algorithm
holdvals1=[]
Testsolution=[]
neglets=[]
#import numpy as np
if sheetname_!='':
   ak=pd.read_excel(FileLocation,usecols=coltouse,sheet_name=sheetname_).values#,sheet_name='AD'
   try:
      holdvals1=pd.read_excel(FileLocation,usecols=[2,3],sheet_name=sheetname_).values
      neglets=pd.read_excel(FileLocation,usecols=[NeglectCol],skiprows=0,sheet_name=sheetname_).values
   except:
      []
else:
   ak=pd.read_excel(FileLocation,usecols=coltouse).values#,sheet_name='AD'
   try:
         neglets=pd.read_excel(FileLocation,usecols=[NeglectCol],skiprows=0).values
         holdvals1=pd.read_excel(FileLocation,usecols=[2,3]).values
         
   except:
      []

#ak=pd.read_csv("actual.csv").values
Usersolution=[]
try:
   Usersolution=[holdvals1[1][0],holdvals1[2][0],holdvals1[0][0],holdvals1[1][1],holdvals1[2][1],holdvals1[0][1]]
   for i in range(12):
      Usersolution.append(0.5)
except:
   []
ak
nums=800
matrix = [[7] ]

#solutions[0][0]+=1
#print(solutions[1][0])
reallist=[]#*179
reallist2=[]
bigreallist=[]
lent=10000000
negts=[]
ui=-1
for aa in range(len(ak)):
    ui+=1
    #print(ak[aa][0],str(type(ak[aa][0])))
    neg=1
    if len(neglets)>ui: 
      neg=neglets[aa][0]
    if(ak[aa][0]!=None and type(ak[aa][0])!=type("") and ak[aa][0]>0):
       reallist.append(float(ak[aa][0]))
       negts.append([neg])
       Gradients.append(1)
   # else:
   #   if((len(reallist2)<len(reallist)) or len(reallist2)<lent) and len(reallist2)>0:
   #     reallist=reallist2#[:115]
   #     bigreallist=reallist2
   #     lent=len(reallist2)
   #   reallist2=[]
#if((len(reallist2)<len(reallist)) or len(reallist2)<lent) and len(reallist2)>0:
#        reallist=reallist2#[:115]
#        bigreallist=reallist2
#        lent=len(reallist2)
#negts=np.ones((len(reallist),1))
neglets=negts
tenpercent=0.1*len(reallist)
if tenpercent>50:
   tenpercent=50
GRADIENTFACTOR=1-(tenpercent+0.0)/len(reallist)
for i in range(len(reallist)):
    if i < tenpercent:
      #First points
      Gradients[i]=1#1-(GRADIENTFACTOR*(i+1)/tenpercent)**4
    elif i<len(reallist)-tenpercent:
      Gradients[i]=1-GRADIENTFACTOR
    else:
      #last 10 percent
      #Gradually increase 
      h=1#+GRADIENTFACTOR-(GRADIENTFACTOR*(len(reallist)-i-1)/tenpercent)**0.1
      if i>=len(reallist)-4:
         h=1000
      Gradients[i]=h#1-GRADIENTFACTOR+(GRADIENTFACTOR*(len(reallist)-i-1)/tenpercent)**2
#gh=Gradients[-50:]
Gradients=np.ones(len(Gradients))#use this to disable gradients
#Gradients=np.array(Gradients)#use this to enable gradients
reallist2=[]
bigreallist=reallist
reallist=np.array(reallist)
#reallist=reallist[:117]
solutions=[]#[[0.7]*6*3]
maxq=float(np.max(reallist))
for a in range(nums):
   solutions.append([random.random()*0.001]*(3*ZONESOFDECLINES)*3)
   lastvalue=maxq
   for i in range(ZONESOFDECLINES):
      solutions[-1][i*3+2]=lastvalue*(0.5+(random.random()-random.random())*0.1)
      lastvalue=solutions[-1][i*3+2]
   #solutions[-1][2]=maxq*(0.7+(random.random()-random.random())*0.1)
   #solutions[-1][5]=maxq*(0.3+(random.random()-random.random())*0.1)
   #solutions[-1][2]=103
   #solutions[-1][5]=27
neglections=[1]*len(reallist)
ih=0
while(ih<len(reallist) and ih<len(neglets)):
   neglections[ih]=float(neglets[ih][0])
   if(math.isnan(neglections[ih])):
      neglections[ih]=0
   ih+=1
##

predictions=[0]*len(reallist)
errors=[0]*len(solutions)
listr=[50]*len(reallist)
listr=np.array(listr)
def mutatesolution(solutions,indx):
    sols=solutions[indx]
    #print(sols)
    u=random.random()
    i=random.randint(0,len(sols)+5)
    if(i<ZonesCap):
      #print(i)
      up=sols[(i)*2+ZonesCap]
      down=sols[(i)*2+ZonesCap+1]
      if u>0.5:
         sols[i]*=(1+(random.random()*up-random.random()*down)*0.3)
      else:
         sols[i]+=(random.random()*up-random.random()*down)#*0.1
      if(sols[i]<0 and i>=0 ):
         sols[i]=0
      if( sols[i]>1 and (i+1)%3!=0 ):
         sols[i]=1
    elif(i<len(sols)):
      if u>0.5:
         sols[i]*=(1+(random.random()-random.random())*0.3)
      else:
         sols[i]+=(random.random()-random.random())*0.01#*0.01#*sols[i]
      if(sols[i]<0.0001):
         sols[i]=0.0001
      if(sols[i]>1):
         sols[i]=1

def copysolution(solutions,indx,stx,copies):
    singlesolution=solutions[indx]
    #print(singlesolution)
    i=0
    while(i<copies):
      ax=0
      targeti=indx*copies+stx+i
      #print(targeti)
      #print(indx,i,targeti)
      while(ax<len(singlesolution)):
         solutions[targeti][ax]=singlesolution[ax]
         ax+=1
      i+=1
      #print(i)
      rn=25#random.randint(0,25)
      for il in range(rn):
        mutatesolution(solutions,targeti)
def sort_by_another_list(target_list, reference_list):
    # Sort target_list based on the ascending order of reference_list
    sorted_pairs = sorted(zip(reference_list, target_list), key=lambda x: x[0])

    # Extract the sorted target_list
    return [x[1] for x in sorted_pairs]

# Example usage
reference_list = [2.5, 3.7, 1.2, 4.9]  # Determines the order (sorted in ascending)
target_list = ['A', 'B', 'C', 'D']  # Elements to be sorted accordingly

sorted_target = sort_by_another_list(target_list, reference_list)
#print(sorted_target)  # Output: ['C', 'A', 'B', 'D']
#now search for best solutions
step=0
startday=0
endday=len(reallist)
#fig = plt.figure(num='Decline Curve fitting By GA')
plt.ion()
fig, ax = plt.subplots()
#plt.xlim(-30,len(reallist)*1.1)
plt.ylim(0,maxq*1.1)
#plt.ylim(-maxq,maxq*1.1)
#plt.yscale("log")
fig.canvas.manager.set_window_title('Decline Curve fitting By GA')
Days=[1]*len(reallist)
for i in range(len(Days)):
   Days[i]=i+1
Days=np.array(Days)
line1 = ax.scatter(Days,reallist,label='original data', color='k',s=4)\
#if RemoveOutliers=='y':
line1_2 = ax.scatter([],[],label='Ignored data', color='r',s=4)
usererr=-1
try:
   calculateareafromsolution(Usersolution,0,len(listr))
   usererr=calctwolistserror(reallist,listr,neglections,Gradients)
   #ax.plot(Days,listr,label='User model', color='r')
   if ZONESOFDECLINES==2:
      solutions[0]=Usersolution
except:
   []
calculateareafromsolution(solutions[1],0,len(listr))#,listr)

linesofzones=[]
colors=['y','b','C1']
for i in range(ZONESOFDECLINES):
    lnt,=ax.plot(Days,np.zeros(len(listr)),label=f'Zone {i+1}',color=colors[i],alpha=0.5)
    linesofzones.append(lnt)
line2, = ax.plot(Days,listr,label='Model Prediction', color='g',linewidth=2.5,alpha=0.75)
text = ax.text(0.0, 1.005, 'Starting...', fontsize=10, color='blue',transform=ax.transAxes)#, ha='center')
text2 = ax.text(0.7, 0.45, 'Starting...', fontsize=10, color='blue',transform=ax.transAxes)#, ha='center')
#fig = plt.figure()

# Set the window title
#fig.tit("Decline Curve fitting By GA")

plt.legend()
s=""
roundoferr=4
roundofvalues=6
myones=np.ones(len(Gradients))#Gradients#
vh=Gradients[-1]
while (step<=10000):
    if keyboard.is_pressed('esc') :#and is_interactive():  # Exit condition if 'esc' is pressed
        print("\nExiting...")
        break
    i=0
    minerr=100000000000000
    bestindex=0
    while(i<len(solutions)):
       s1=solutions[i]
       #print(s1)
       calculateareafromsolution(s1,startday,endday)#,listr)
       mse=calctwolistserror(reallist,listr,neglections,Gradients)
       if(s1[0]<s1[3] or s1[3]<0.0001):#or s1[3]>0.15/365 or s1[3]>0.3/365 #or s1[4]>0.4
          mse*=100
      
      # mse+=s1[3]**0.5*30
       #print(mse)
       #print(s1)
       if np.isnan(mse):
          mse=100000000000000000000000000
       errors[i]=mse+additionalmse[0]
       if mse<minerr:
          minerr=mse
          bestindex=i
       i+=1
    #mutate
    #ik=0
    #while ik<len(solutions[bestindex]):
    #    solutions[0][ik]=solutions[bestindex][ik]+0.0
    #    ik+=1
    solutions=sort_by_another_list(solutions,errors)
    i=0
    copies=25
    stx=100
    stx2=50
    while(i<stx2):
       copysolution(solutions,i,stx,copies+copies-i)
       i+=1
    for sa in solutions:
         []
          #solutions[0][1+3*i]
          #for i in range(ZONESOFDECLINES):
          #   sa[1+3*i]=0#Force Exponensial
    calculateareafromsolution(solutions[0],0,len(listr))#,listr)
    if(step%10==0):
        s="\r"+ str(step)+" - Lowest Error:"+str(minerr)+" best index:"+str(bestindex)+"\nBest Solution: "+"a1: "+str(solutions[0][0])+" ,b1: "+str(solutions[0][1])+" ,qi1: "+str(solutions[0][2])+" ,a2: "+str(solutions[0][3])+" ,b2:"+str(solutions[0][4])+" ,qi2: "+str(solutions[0][5])+"\nParams: "+str(solutions[0][6:])+"\r\n\r"
        clear_screen()#os.system('cls')
        sys.stdout.write(s)
    js= ''#f'Qi1: {round(solutions[0][2],roundofvalues)}\na1: {round(solutions[0][0],roundofvalues)}\nb1: {round(solutions[0][1],roundofvalues)}\nQi2: {round(solutions[0][5],roundofvalues)}\na2: {round(solutions[0][3],roundofvalues)}\nb2: {round(solutions[0][4],roundofvalues)}'
    for i in range(ZONESOFDECLINES):
       ik=i+1
       js+=f'Qi{ik}: {round(solutions[0][2+3*i],roundofvalues)}\na{ik}: {round(solutions[0][0+3*i],roundofvalues)}\nb{ik}: {round(solutions[0][1+3*i],roundofvalues)}\n'
    text2.set_text(js)
    oldmd=errmode
    errmode=0
    excelerror= calctwolistserror(reallist,listr,neglections,myones)
    errmode=1
    mseerror=calctwolistserror(reallist,listr,neglections,myones)
    ignores=len(reallist)-np.sum(neglections)
    #calctwolistserror(reallist,listr,neglections)
    if step%PERIODOFOUTLIERS==0 and step>0 and RemoveOutliers=='y':
       #remove outliers
      # errmode=oldmd
       errk=calcainglepointerr(reallist,listr,myones,myones)
       mJse=float(np.sum(errk))
       if(errmode==1):
         mJse/=np.sum(neglections)
       errk=calcainglepointerr(reallist,listr,myones,myones)
       for i in range(len(neglections)):
          if errk[i]>OUTLIERLIMIT*mJse:#/reallist[i]**0.1
             neglections[i]=0
          else :
            neglections[i]=1
    if step%PERIODOFOUTLIERS==0:
       xdata=[]
       ydata=[]
       ignx=[]
       igny=[]
       
       for i in range(len(neglections)):
          if( neglections[i]>0):
             xdata.append(Days[i])
             ydata.append(reallist[i])
          else:
             ignx.append(Days[i])
             igny.append(reallist[i])
       line1.set_offsets(np.c_[xdata,ydata])
    #   if RemoveOutliers=='y':
       line1_2.set_offsets(np.c_[ignx,igny])
      # ignores=len(ignx)
       del ignx
       del igny
       del xdata
       del ydata
    dx=0
    daylst=0
    for d in Days:
       jd=neglections[dx]
       if jd==1:
          daylst=d
       dx+=1
    cumoil,finalday=calccumoiluntileconomiclimitfromsolution(solutions[0],daylst+1)
    errmode=oldmd
    #usererr
    txt=f'Iteration: {step+1} Error: {round(minerr,roundoferr)}, Relative SE(Excel): {round(excelerror,roundoferr)}, MSE: {round(mseerror,roundoferr)}'
    txt+='\n'
    if usererr!=-1:
       txt+='User Error:'+str(round(usererr,roundoferr))
    txt+=f', Points ignored: {int(ignores)}/{len(reallist)}\nExpected Cum_Oil: {cumoil:.0f} bbl at day: {finalday} '
    text.set_text(txt)
    if(step%1==0):
        line2.set_ydata(listr)
        indt=0
        for lntr in linesofzones:
           calccertainZone(solutions[0],0,len(listr),indt)
           lntr.set_ydata(listr)
           indt+=1
        #calculateareafromsolution(solutions[0],0,len(listr))
        
       # line2.
        #plt.draw()
        plt.pause(0.0001)
   # print(step," - best mse:",minerr," best index:",bestindex,"\nBest Solution: ","a1: ",solutions[0][0]," ,b1: ",
   #       solutions[0][1]," ,qi1: ",solutions[0][2]," ,a2: ",solutions[0][3]," ,b2:",solutions[0][4]," ,qi2: ",solutions[0][5]
   #       ,"\nParams: ",solutions[0][6:])
    #if step==0:
    #  time.sleep(12)
    step+=1
   # time.sleep(0.1)
#try:
#    with open('Result.txt', 'w') as file:
#        file.write(s)
#except Exception as ex:
#   print(ex)
#print("Data has been saved into file")

# Text you want to copy
# Copy text to clipboard
s=""
for a in neglections:
   s+=str(a)+"\n"
pyperclip.copy(s)
print("Neglection list has been copied to clip Board")
plt.ioff()  # Turn off interactive mode
plt.show() 