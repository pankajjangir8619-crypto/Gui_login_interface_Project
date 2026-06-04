from tkinter import *
from PIL import ImageTk, Image
import signup
from tkinter import messagebox
import ast


def login_details(username, password):

    file = open("user_details.txt", "r")
    data = ast.literal_eval(file.read())
    file.close()

    if username == data["username"] and password == data["password"]:

        messagebox.showinfo("Welcome", "Successfully Login !!!!")

    else:
        messagebox.showwarning("Invalid","Username or Password Incorrect !!!"
        )





def login_click(username, password):
    pass


def signup_click():
    root.destroy()
    signup.signup_pg()
    

    
root=Tk()

root.geometry("1920x1800")
root.title("Login Screen")
root.config(background='#682A33')

img= Image.open("User_login_interface project/assest/User_logo.png")
img = img.resize((200,200))
photoImage = ImageTk.PhotoImage(image=img)

label=Label(root,
            compound=TOP,
            image=photoImage,
               text = "Login Here ⬇️",
               bg ='#682A33',
              font=("Arial Black", 40, "bold"),
              fg = "White"
            )
label.pack()

user_frame = Frame(root, bg ='#682A33')
user_frame.pack(pady=30)

user_label = Label(user_frame,
              text = "Username",
              bg ='#682A33',
              font=("Arial Black", 20, "bold"),
              fg = "White", 
              width=10)
user_label.pack(side=LEFT)
user_entry = Entry(user_frame, 
                   bg ='black',
              font=("Arial Black", 20, "bold"),
              fg = "White",
              width=20)
user_entry.pack()



password_frame = Frame(root, bg ='#682A33')
password_frame.pack()

password_label = Label(password_frame,
              text = "Password",
              bg ='#682A33',
              font=("Arial Black", 20, "bold"),
              fg = "White",
              width=10)
password_label.pack(side=LEFT)

password_entry = Entry(
    password_frame,
    show="*",
    bg='black',
    font=("Arial Black", 20, "bold"),
    fg="White",
    width=20
)

password_entry.pack()


btn_frame = Frame(root, bg ='#682A33')
btn_frame.pack(pady=50)

btn_login = Button(btn_frame,
                   text='Login',
                   command=lambda:login_details(user_entry.get(), 
                                           password_entry.get()),
                   bg ='light green',
              font=("Arial Black", 20, "bold"),
              fg = "White",
              width=10,
              bd = 5,
              relief='raised')
btn_login.pack(side=LEFT, padx=30)





btn_sign = Button(btn_frame,
                   text='Sign Up',
                   command=signup_click,
                   bg ='orange',
              font=("Arial Black", 20, "bold"),
              fg = "White",
              width=10,
              bd = 5,
              relief='raised')
btn_sign.pack(side=LEFT, padx=30)




    


root.mainloop()