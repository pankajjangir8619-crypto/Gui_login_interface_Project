from tkinter import *
from PIL import ImageTk, Image
from tkinter import messagebox



def register_details(username, password, mobile, email):

    if username!="" and password!="" and mobile != "" and email!="":

       file = open("user_details.txt", 'w') 
       file.write(str({'username':username, 'password':password, 'mobile':mobile,'email':email }))
       file.close()  
       messagebox.showinfo("Registeration Successful!!!", "All details are saved!!!")

    else:
            messagebox.showwarning("Blank detected", "Kindly Fill All The Details!!! ")
    
def signup_pg():
    
    signup_root = Tk()
    
    signup_root.geometry("1920x1800")
    signup_root.title("Regestration screen")
    signup_root.config(background='#682A33')
    
    
    img= Image.open("User_login_interface project/assest/signup_logo.png")
    img = img.resize((250,220))
    photoImage = ImageTk.PhotoImage(image=img)
    
    label=Label(signup_root,
                compound=TOP,
                image=photoImage,
                text="Regester here ⬇️",
                    bg='#682A33',
                  font=("Arial Black", 25, "bold"),
                  fg = "White"
                )
    label.pack()
    
    
    user_frame = Frame(signup_root, bg ='#682A33')
    user_frame.pack(pady=20)
    
    user_label = Label(user_frame,
                  text = "Username",
                  bg ='#682A33',
                  font=("Arial Black", 17, "bold"),
                  fg = "White", 
                  width=10)
    user_label.pack(side=LEFT)
    user_entry = Entry(user_frame, 
                       bg ="orange",
                  font=("Arial Black", 17, "bold"),
                  fg = "black",
                  width=20,
                  bd=2,              # Border width
                  relief="solid")
    user_entry.pack()
    
    
    
    password_frame = Frame(signup_root, bg ='#682A33')
    password_frame.pack()
    
    password_label = Label(password_frame,
                  text = "Password",
                  bg ='#682A33',
                  font=("Arial Black", 17, "bold"),
                  fg = "white",
                  width=10)
    password_label.pack(side=LEFT)

    password_entry = Entry(password_frame,
                  show="*",
                  bg='orange',
                  font=("Arial Black", 17, "bold"),
                  fg="black",
                  width=20,
                  bd=2,
                  relief="solid")

    password_entry.pack()
    
    
    
    
    mobile_frame = Frame(signup_root, bg ='#682A33')
    mobile_frame.pack(pady=30)
    
    mobile_label = Label(mobile_frame,
                  text = "Mobile no.",
                  bg ='#682A33',
                  font=("Arial Black", 17, "bold"),
                  fg = "White",
                  width=10)
    mobile_label.pack(side=LEFT)
    
    mobile_entry = Entry(mobile_frame, 
                       bg ='orange',
                  font=("Arial Black", 17, "bold"),
                  fg = "black",
                  width=20,
                  bd=2,              # Border width
                  relief="solid")
    mobile_entry.pack()
    
    
    
    
    email_frame = Frame(signup_root, bg ='#682A33')
    email_frame.pack()
    
    email_label = Label(email_frame,
                  text = "Email",
                  bg ='#682A33',
                  font=("Arial black", 17, "bold"),
                  fg = "White",
                  width=10)
    email_label.pack(side=LEFT)
    
    email_entry = Entry(email_frame, 
                       bg ='orange',
                  font=("Arial black", 17, "bold"),
                  fg = "black",
                  width=20,
                  bd=2,              # Border width
                  relief="solid"
                  )
    email_entry.pack()
    
    
    
    
    
    btn_frame = Frame(signup_root, bg ='#682A33')
    btn_frame.pack(pady=30)
    
    btn_register = Button(btn_frame,
                       text='Register',
                       command=lambda: register_details(user_entry.get(), 
                                                     password_entry.get(),
                                                     mobile_entry.get(),
                                                     email_entry.get()),

                       bg ='green',
                  font=("Arial Black", 20, "bold"),
                  fg = "White",
                  width=15,
                  bd = 5,
                  relief='raised')
    btn_register.pack(side=LEFT, padx=10)

    
    
    
    signup_root.mainloop()
signup_pg()