from tkinter import *
from tkinter import ttk
from PIL import ImageTk, Image
import  tkinter.messagebox
import os
import pygame
class myclass:
    def __init__(self):
        
        self.i=0
        #-----forms------
        self.root=Tk()
        self.w=self.root.winfo_screenwidth()
        self.h=self.root.winfo_screenheight()
        self.root.geometry("%dx%d+0+0"%(self.w,self.h))
        self.root.overrideredirect(1)
        #------main canvas--------
        self.canvas=Canvas(self.root,width=self.w, height=self.h)
        self.canvas.pack()

        self.img1_atm=Image.open("atm1.png")
        self.resize_image_atm = self.img1_atm.resize((int(self.w) ,int(self.h)))
        self.img2_atm = ImageTk.PhotoImage(self.resize_image_atm)
        self.canvas.create_image(0,0,anchor=NW,image=self.img2_atm)
        #-------quit button---------
        self.button1 = Button(self.root, text = "Quit", command = self.b1, anchor = NW)
        self.button1.config(width = 3, activebackground = "#8b8e9e", relief = FLAT)
        self.button1.pack()
        self.button1_window = self.canvas.create_window(10, 10, anchor=NW, window=self.button1)
        #-----num board---------
        self.frame=ttk.Labelframe(self.root)
        self.frame.pack()
        self.frame.place(x=1100,y=500)
        #self.img_numboard =PhotoImage(file="num board1.png")
        #self.img2_numboard= self.img_numboard.subsample(2, 2)
        #self.label = Label(self.frame, image = self.img2_numboard)
        #self.label.pack()
        

        #==number of the board===
      
        self.img1=PhotoImage(file="num1.png")
        self.img1_1= self.img1.subsample(7, 7)
        self.btn1=Button(self.frame,width=60,height=60,command=self.insert1
                        ,image=self.img1_1).grid(row=2,column=0,padx=4,pady=4)
        self.img2=PhotoImage(file="num2.png")
        self.img2_1= self.img2.subsample(7, 7)
        self.btn2=Button(self.frame,width=60,height=60,command=self.insert2
                        ,image=self.img2_1).grid(row=2,column=1,padx=2,pady=2)
        self.img3=PhotoImage(file="num3.png")
        self.img3_1= self.img3.subsample(7, 7)
        self.btn3=Button(self.frame,width=60,height=60,command=self.insert3
                        ,image=self.img3_1).grid(row=2,column=2,padx=2,pady=2)
        self.imgcancel=PhotoImage(file="cancel.png")
        self.imgcancel_1= self.imgcancel.subsample(7, 7)
        self.btnclear=Button(self.frame,width=60,height=60,
                             image=self.imgcancel_1).grid(row=2,column=3,padx=2,pady=2)
        #____________________________
        self.img4=PhotoImage(file="num4.png")
        self.img4_1= self.img4.subsample(7, 7)
        self.btn4=Button(self.frame,width=60,height=60,command=self.insert4
                        ,image=self.img4_1).grid(row=3,column=0,padx=2,pady=2)
        self.img5=PhotoImage(file="num5.png")
        self.img5_1= self.img5.subsample(7, 7)
        self.btn5=Button(self.frame,width=60,height=60,command=self.insert5
                        ,image=self.img5_1).grid(row=3,column=1,padx=2,pady=2)
        self.img6=PhotoImage(file="num6.png")
        self.img6_1= self.img6.subsample(7, 7)
        self.btn6=Button(self.frame,width=60,height=60,command=self.insert6
                         ,image=self.img6_1).grid(row=3,column=2,padx=2,pady=2)
        self.imgclear=PhotoImage(file="clear.png")
        self.imgclear_1= self.imgclear.subsample(7, 7)
        self.btncancel=Button(self.frame,width=60,height=60,command=self.insert_clear
                              ,image=self.imgclear_1).grid(row=3,column=3,padx=2,pady=2)
        #________________
        self.img7=PhotoImage(file="num7.png")
        self.img7_1= self.img7.subsample(7, 7)
        self.btn7=Button(self.frame,width=60,height=60,command=self.insert7
                        ,image=self.img7_1).grid(row=4,column=0,padx=2,pady=2)
        self.img8=PhotoImage(file="num8.png")
        self.img8_1= self.img8.subsample(7, 7)
        self.btn8=Button(self.frame,width=60,height=60,command=self.insert8
                        ,image=self.img8_1).grid(row=4,column=1,padx=2,pady=2)
        self.img9=PhotoImage(file="num9.png")
        self.img9_1= self.img9.subsample(7, 7)
        self.btn9=Button(self.frame,width=60,height=60,command=self.insert9
                        ,image=self.img9_1).grid(row=4,column=2,padx=2,pady=2)
        self.imgenter=PhotoImage(file="Enter.png")
        self.imgenter_1= self.imgenter.subsample(7, 7)
        self.btn9=Button(self.frame,width=60,height=60,command=self.insert_enter
                        ,image=self.imgenter_1).grid(row=4,column=3,padx=2,pady=2)
        #________________
        self.img00=PhotoImage(file="num00.png")
        self.img00_1= self.img00.subsample(7, 7)
        self.btn00=Button(self.frame,width=60,height=60,command=self.insert00
                         ,image=self.img00_1).grid(row=5,column=0,padx=2,pady=2)
        self.img0=PhotoImage(file="num0.png")
        self.img0_1= self.img0.subsample(7, 7)
        self.btn0=Button(self.frame,width=60,height=60,command=self.insert0
                         ,image=self.img0_1).grid(row=5,column=1,padx=2,pady=2)
        self.img000=PhotoImage(file="num000.png")
        self.img000_1= self.img000.subsample(7, 7)
        self.btn000=Button(self.frame,width=60,height=60,command=self.insert000
                         ,image=self.img000_1).grid(row=5,column=2,padx=2,pady=2)
        #==arrows of the screen==

        self.img_arrow_left=PhotoImage(file="arrowL1.png") #ba grid natoonestam dorostesh konam
        self.img_arrow_left_resized= self.img_arrow_left.subsample(12, 12)
        
        self.btnArrowL1=Button(self.root,width=50,height=30,relief=RAISED,
                                image=self.img_arrow_left_resized, borderwidth=0)
        self.btnArrowL1.pack()
        self.btnArrowL1.place(x=173,y=405)
        
        self.btnArrowL2=Button(self.root,width=50,height=30,relief=RAISED,
                                image=self.img_arrow_left_resized, borderwidth=0)
        self.btnArrowL2.pack()
        self.btnArrowL2.place(x=170,y=450)
        
        self.btnArrowL3=Button(self.root,width=50,height=30,relief=RAISED,
                                image=self.img_arrow_left_resized, borderwidth=0)
        self.btnArrowL3.pack()
        self.btnArrowL3.place(x=165,y=495)

        self.btnArrowL4=Button(self.root,width=50,height=30,relief=RAISED,
                                image=self.img_arrow_left_resized, borderwidth=0)
        self.btnArrowL4.pack()
        self.btnArrowL4.place(x=163,y=540)
        

        self.img_arrow_right=PhotoImage(file="arrowR1.png") 
        self.img_arrow_right_resized= self.img_arrow_right.subsample(9, 9)
        
        self.btnArrowR1=Button(self.root,width=53,height=28,relief=RAISED,
                                image=self.img_arrow_right_resized, borderwidth=0)
        self.btnArrowR1.pack()
        self.btnArrowR1.place(x=848,y=404)
        
        self.btnArrowR2=Button(self.root,width=53,height=28,relief=RAISED,
                                image=self.img_arrow_right_resized, borderwidth=0)
        self.btnArrowR2.pack()
        self.btnArrowR2.place(x=848,y=450)
        
        self.btnArrowR3=Button(self.root,width=53,height=28,relief=RAISED,
                                image=self.img_arrow_right_resized, borderwidth=0)
        self.btnArrowR3.pack()
        self.btnArrowR3.place(x=848,y=496)

        self.btnArrowR4=Button(self.root,width=53,height=28,relief=RAISED,
                                image=self.img_arrow_right_resized, borderwidth=0)
        self.btnArrowR4.pack()
        self.btnArrowR4.place(x=848,y=542)

        self.page1()

        #-----------entry-------
        '''self.e1=Entry(self.canvas1,width=10,font='arial')
        self.e1.pack()
        self.e1.place(x=100,y=100)'''

    def page1(self):
        self.Toplevel_1=Toplevel(self.root)
        self.Toplevel_1.geometry("615x315+225+313")
        self.Toplevel_1.overrideredirect(1)
        self.Toplevel_1.wm_attributes("-topmost",True)
        
        #self.window.wm_transient(self.root)
        #------sub canvas--------
        self.canvas1=Canvas(self.Toplevel_1,width=615, height=315)
        self.canvas1.pack()
        
        self.img_saderat=Image.open("saderat1.png")
        self.resize_image_saderat = self.img_saderat.resize((615 ,313))
        self.img2_saderat = ImageTk.PhotoImage(self.resize_image_saderat)
        self.canvas1.create_image(0,0,anchor=NW,image=self.img2_saderat)
       
        #-----------text-------
        language1 = self. canvas1. create_text(580,110,fill='#3939e1',font=("BNazanin",20,"bold"),text="فارسي")
        language2 = self. canvas1. create_text(55,110,fill='#3939e1',font=("BNazanin",18,"bold"),text="English")
        language_guide=self. canvas1. create_text(300,50,fill='#3939e1',font=("BNazanin",15,"bold")
                                                  ,text="لطفا زبان مورد نظر خود را انتخاب نماييد \n Please choose your language")
        self.btnArrowR1.config(command=self.page2)
        
        
    def page2(self):
        #self.Toplevel_1.withdraw()
        self.Toplevel_2=Toplevel(self.root)
        self.Toplevel_2.geometry("615x315+225+313")
        self.Toplevel_2.overrideredirect(1)
        self.Toplevel_2.wm_attributes("-topmost",True)
        
        #self.window.wm_transient(self.root)
        #------sub canvas--------
        self.canvas2=Canvas(self.Toplevel_2,width=615, height=315)
        self.canvas2.pack()
        
        self.img_saderat=Image.open("saderat1.png")
        self.resize_image_saderat = self.img_saderat.resize((615 ,313))
        self.img2_saderat = ImageTk.PhotoImage(self.resize_image_saderat)
        self.canvas2.create_image(0,0,anchor=NW,image=self.img2_saderat)
        
        #-----------text-------
        note_guide_2=self. canvas2. create_text(300,50,fill='#3939e1',font=("BNazanin",15,"bold")
                                                  ,text="  لطفا رمز خود را وارد نموده  \nو سپس کليد تاييد را فشار دهيد")
        self.e1= Entry(self. canvas2, show="*", width=10,font=50,justify=CENTER)
        self.e1.pack()
        self.e1.place(x=260,y=90)
        #if len(self.e1.get()) > 5:
         #   self.e1.delete(1, END)
    '''def character_limit(self):
        if len(self.e1.get()) > 0:
            self.e1.set(self.e1.get()[:5])

        self.e1.trace("w", lambda *args: character_limit(self.e1))'''

        #self.frame.pack_forget() 
        #self.text= Text(self.window, width= 10, height= 12, background=
                   # "gray71",foreground="#fff",font= ('Sans Serif', 13, 'italic bold'))
        #self.text.insert(INSERT, "Write Something About Yourself")
        #self.text.pack(expand= 1, fill= BOTH)

        #self.page1=Frame(self.root,width=615, height=315)
        #self.page1.pack()

        #self.T = Text(self.canvas1, height = 5, width = 5,font=("BNazanin",30,"bold"))
        #self.T.insert(END, "فارسي")
        #self.T.pack()
    def insert0(self):
        value0='0' 
        self.e1.insert(END,value0)
    def insert00(self):
        value00='00'
        self.e1.insert(END,value00)
    def insert000(self):
        value000='000'
        self.e1.insert(END,value000)
    def insert1(self):
        value1='1' 
        self.e1.insert(END,value1)
    def insert2(self):
        value2='2' 
        self.e1.insert(END,value2)
    def insert3(self):
        value3='3'  
        self.e1.insert(END,value3)
    def insert4(self):
        value4='4' 
        self.e1.insert(END,value4)
    def insert5(self):
        value5='5' 
        self.e1.insert(END,value5)
    def insert6(self):
        value6='6'
        self.e1.insert(END,value6)
    def insert7(self):
        value7='7'  
        self.e1.insert(END,value7)  
    def insert8(self):
        value8='8' 
        self.e1.insert(END,value8)
    def insert9(self):
        value9='9'
        self.e1.insert(END,value9)
    def insert_enter(self):
        password=self.e1.get()
        if password=='1111':
            self.page3()
        else:
            a='رمز عبور اشتباه است'
            note_guide_3=self.canvas2.create_text(312,125,fill='#3939e1',font=("BNazanin",15,"bold")
                                                  ,justify=CENTER,text=a)
            self.e1.delete(0, 'end')
            #b=self.canvas1.delete(note_guide_3)
            self.Toplevel_2.after(2000, self.canvas2.delete, note_guide_3)       
    def insert_clear(self):
        c=len(str(self.e1.get()))
        self.e1.delete(c-1)


    def page3(self):
        #self.Toplevel_2.withdraw()
        self.Toplevel_3=Toplevel(self.root)
        self.Toplevel_3.geometry("615x315+225+313")
        self.Toplevel_3.overrideredirect(1)
        self.Toplevel_3.wm_attributes("-topmost",True)
        
        #self.window.wm_transient(self.root)
        #------sub canvas--------
        self.canvas3=Canvas(self.Toplevel_3,width=615, height=315)
        self.canvas3.pack()
        
        self.img_saderat=Image.open("saderat1.png")
        self.resize_image_saderat = self.img_saderat.resize((615 ,313))
        self.img2_saderat = ImageTk.PhotoImage(self.resize_image_saderat)
        self.canvas3.create_image(0,0,anchor=NW,image=self.img2_saderat)
        #-------text-----------------
        self.text1 = self. canvas3. create_text(120,110,fill='#3939e1',font=("Far_Bank",18,"bold"),text="دريافت مبلغ 300,000 ريال")
        self.text2 = self. canvas3. create_text(125,155,fill='#3939e1',font=("Far.BankRegular",18,"bold"),text="دريافت مبلغ 2,000,000 ريال")
        self.text3 = self. canvas3. create_text(125,200,fill='#3939e1',font=("ABankRegular",18,"bold"),text="انتقال وجه و اقساط تسهيلات")
        self.text4 = self. canvas3. create_text(125,240,fill='#3939e1',font=("ABankRegular",18,"bold"),text="خدمات پرداخت و انواع قبوض")
        self.text5 = self. canvas3. create_text(485,110,fill='#3939e1',font=("ABankRegular",18,"bold"),text="دريافت مبلغ 1,200,000 ريال")
        self.text6 = self. canvas3. create_text(530,155,fill='#3939e1',font=("ABankRegular",18,"bold"),text="دريافت مبالغ ديگر")
        self.text7 = self. canvas3. create_text(560,200,fill='#3939e1',font=("ABankRegular",18,"bold"),text="اعلام مانده")
        self.text8 = self. canvas3. create_text(550,240,fill='#3939e1',font=("ABankRegular",18,"bold"),text="خدمات شارژ")
        #-------buttons----------------
    ''' self.btnArrowL1.config(command=self.page4())
        self.btnArrowL2.config(command=self.page4())
        self.btnArrowL3.config(command=)
        self.btnArrowL4.config(command=)
        self.btnArrowR1.config(command=self.page4())
        self.btnArrowR2.config(command=)
        self.btnArrowR3.config(command=)
        #self.btnArrowR4.config(command=)'''
    def page4(self):
        #self.Toplevel_3.withdraw()
        self.Toplevel_4=Toplevel(self.root)
        self.Toplevel_4.geometry("615x315+225+313")
        self.Toplevel_4.overrideredirect(1)
        self.Toplevel_4.wm_attributes("-topmost",True)
        
        #self.window.wm_transient(self.root)
        #------sub canvas--------
        self.canvas4=Canvas(self.Toplevel_4,width=615, height=315)
        self.canvas4.pack()
        
        self.img_saderat=Image.open("saderat1.png")
        self.resize_image_saderat = self.img_saderat.resize((615 ,313))
        self.img2_saderat = ImageTk.PhotoImage(self.resize_image_saderat)
        self.canvas4.create_image(0,0,anchor=NW,image=self.img2_saderat)
        #-------text-----------------
        a='لطفا انتخاب نماييد'
        note_guide_3=self.canvas2.create_text(312,100,fill='#3939e1',font=("BNazanin",15,"bold")
                                            ,text=a)
        self.text_no_reciept = self. canvas4. create_text(125,155,fill='#3939e1',font=("Far.BankRegular",18,"bold"),text="عدم دريافت رسيد")
        self.text_back = self. canvas4. create_text(125,200,fill='#3939e1',font=("ABankRegular",18,"bold"),text="بازگشت به صفحه ي قبل")
        self.text_reciept = self. canvas4. create_text(530,155,fill='#3939e1',font=("ABankRegular",18,"bold"),text="دريافت رسيد")
        








    
        
    '''
    def cancel(self):
        Cancel=tkinter.messagebox.askyesno("ATM","می خواهید عملیات قطع شود ؟") 
        if Cancel>0:
            self.root.destroy()
            return  
   '''

    def b1(self):
        os._exit(1)


    def mloop(self):
        self.root.mainloop()

def main():
    x=myclass()
    x.mloop()
    
if __name__=="__main__":main()
