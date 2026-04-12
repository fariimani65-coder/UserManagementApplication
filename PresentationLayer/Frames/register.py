from tkinter import Frame,Label,Button,Entry,Tk,messagebox
from BusinessLagicLayer.user_business_logic import UserBusinessLogic




class RegisterFrame(Frame):
    def __init__(self,window,mein_view):
        super().__init__(window)
        self.user_business = UserBusinessLogic()
        self.mein_view = mein_view

        self.grid_columnconfigure(1,weight=1)

        self.header = Label(self,text="Register Page")
        self.header.grid(row=0,column=1,pady=10,padx=10,sticky="w")
        self.first_name_label = Label(self,text="First Name")
        self.first_name_label.grid(row=1,column=0,pady=(0,10),padx=10,sticky="e")
        self.first_name_entry = Entry(self)
        self.first_name_entry.grid(row=1,column=1,pady=(0,10),padx=(0,10),sticky="we")
        self.last_name_label = Label(self, text="Last Name")
        self.last_name_label.grid(row=2, column=0, pady=(0, 10), padx=10, sticky="e")
        self.last_name_entry = Entry(self)
        self.last_name_entry.grid(row=2, column=1, pady=(0, 10), padx=(0, 10), sticky="we")
        self.user_name_label = Label(self, text="Username")
        self.user_name_label.grid(row=3, column=0, pady=(0, 10), padx=10, sticky="e")
        self.user_name_entry = Entry(self)
        self.user_name_entry.grid(row=3, column=1, pady=(0, 10), padx=(0, 10), sticky="we")
        self.password_label = Label(self, text="Password")
        self.password_label.grid(row=4, column=0, pady=(0, 10), padx=10, sticky="e")
        self.password_entry = Entry(self,show="*")
        self.password_entry.grid(row=4, column=1, pady=(0, 10), padx=(0, 10), sticky="we")

        self.show_password_button = Button(self,text="Show Password",command=self.show_password_button_clicked)
        self.show_password_button.grid(row=6,column=1,pady=(0,10),padx=(0,10),sticky="w")

        self.submit_button = Button(self,text="Submit",command=self.submit_button_clicked)
        self.submit_button.grid(row=5,column=1,pady=(0,10),padx=(0,10),sticky="w")
        self.go_to_login_button = Button(self,text="Go to login",command=self.go_to_login)
        self.go_to_login_button.grid(row=7,column=1,pady=(0,10),padx=(0,10),sticky="w")


    def submit_button_clicked(self):
        first_name = self.first_name_entry.get()
        last_name = self.last_name_entry.get()
        username = self.user_name_entry.get()
        password = self.password_entry.get()
        response = self.user_business.register_user(first_name, last_name, username, password)
        if response.success:
            messagebox.showinfo(title="Info", message=response.message)
        else:
            messagebox.showerror(title="Error",message=response.message)





    # Hiding Password
    def show_password_button_clicked(self):
        if self.password_entry.cget('show') == '*':
            self.password_entry.config(show='')
            self.show_password_button.config(text="Hide Password")
        else:
            self.password_entry.config(show='*')
            self.show_password_button.config(text="Show Password")

    def go_to_login(self):
        self.mein_view.switch_frame("Login")
        self.first_name_entry.delete(0,"end")
        self.last_name_entry.delete(0, "end")
        self.user_name_entry.delete(0, "end")
        self.password_entry.delete(0,"end")


