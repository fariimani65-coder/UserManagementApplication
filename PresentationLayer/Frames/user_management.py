
from tkinter import Frame,Label,Button,Entry,messagebox
from tkinter.ttk import Treeview,Combobox
from BusinessLagicLayer.user_business_logic import UserBusinessLogic
from PresentationLayer.window import Window
from DataAccessLayer.user_data_access import UserDataAccess


class UserManagementFrame(Frame):
    def __init__(self,window,mein_view):
        super().__init__(window)
        self.user_business_logic = UserBusinessLogic()
        self.mein_view = mein_view
        self.user_data_access = UserDataAccess()
        self.grid_columnconfigure(0, weight=1)
        self.grid_columnconfigure(1, weight=1)
        self.grid_columnconfigure(2, weight=1)
        self.grid_columnconfigure(3, weight=1)
        self.grid_columnconfigure(4, weight=1)
        self.grid_rowconfigure(3, weight=1)
        self.row_list = []
        self.current_user = None
        self.role = None
        self.id = None
        self.page_number = 1
        self.page_size = 10
        self.total_page = 1


        self.header = Label(self,text="User Management Page")
        self.header.grid(row=0,column=0,columnspan=4,pady=10)
        self.search_entry = Entry(self)
        self.search_entry.grid(row=1,column=0,columnspan=4,pady=(0,10),padx=10,sticky="ew")
        self.search_button = Button(self,text="Search",command=self.search)
        self.search_button.grid(row=1,column=4,pady=(0,10),padx=(0,10))
        self.active_button = Button(self,text="Active",command=self.active_user)
        self.active_button.grid(row=2,column=0,pady=(0,10),padx=10,sticky="w")
        self.deactive_button = Button(self, text="Deactive",command=self.deactive_user)
        self.deactive_button.grid(row=2, column=1, pady=(0, 10), padx=(0,10), sticky="w")
        self.pending_button = Button(self, text="Pending",command=self.pending_user)
        self.pending_button.grid(row=2, column=2, pady=(0, 10), padx=(0,10), sticky="w")
        self.change_role_button = Button(self, text="Change Role",command=self.change_role_clicked)
        self.change_role_button.grid(row=2, column=3, pady=(0, 10), padx=(0,10), sticky="w")
        self.back_button = Button(self, text="Back", command=self.back_button_clicked)
        self.back_button.grid(row=2, column=4, pady=(0, 10), padx=(0, 10), sticky="e")
        self.previuse_page_button = Button(self,text="Previuse Page",command=self.previuse_page)
        self.previuse_page_button.grid(row=4,column=0,padx=10,pady=(0,10),sticky="e")
        self.page_label = Label(self,text=f"Page {self.page_number}")
        self.page_label.grid(row=4,column=1,pady=(0,10),padx=10)
        self.next_page_button = Button(self, text="Next Page",command=self.next_page)
        self.next_page_button.grid(row=4, column=1, padx=10, pady=(0, 10),sticky="w")


        self.user_treeview = Treeview(self,columns=("firstname","lastname","username","status","role"))
        self.user_treeview.grid(row=3,column=0,columnspan=5,pady=(0,10),padx=10,sticky="wesn")
        self.user_treeview.heading("#0",text="NO")
        self.user_treeview.heading("#1", text="Firstname")
        self.user_treeview.heading("#2", text="Lastname")
        self.user_treeview.heading("#3", text="Username")
        self.user_treeview.heading("#4", text="Status")
        self.user_treeview.heading("#5", text="Role")
        self.user_treeview.column("#0",width=70)




    def set_current_user(self,user):
        self.current_user = user
        response = self.user_business_logic.get_user_management_list(user)
        if response.success:
            user_list = response.data
            self.load_data_treeview(user_list)
        else:
            messagebox.showerror(title="Error",message=response.message)
            self.mein_view.switch_frame("Login")


    def load_data_treeview(self,user_list):

        for row in self.row_list:
            self.user_treeview.delete(row)
        self.row_list.clear()
        row_number = 1
        for user in user_list:
            row = self.user_treeview.insert("","end",iid=user.id,text=str(row_number),values=(user.firstname,user.lastname,user.username,user.get_status(),user.get_role()))

            self.row_list.append(row)
            row_number+=1

    def active_user(self):
        id_list = self.user_treeview.selection()
        self.user_business_logic.active_user(id_list)
        response = self.user_business_logic.get_user_management_list(self.current_user)
        if response.success:
            user_list = response.data
            self.load_data_treeview(user_list)
        else:
            messagebox.showerror(title="Error",message=response.message)
            self.mein_view.switch_frame("Login")


    def deactive_user(self):
        id_list = self.user_treeview.selection()
        self.user_business_logic.deactive_user(id_list)
        response = self.user_business_logic.get_user_management_list(self.current_user)
        if response.success:
            user_list = response.data
            self.load_data_treeview(user_list)
        else:
            messagebox.showerror(title="Error", message=response.message)
            self.mein_view.switch_frame("Login")

    def pending_user(self):
        id_list = self.user_treeview.selection()
        self.user_business_logic.pending_user(id_list)
        response = self.user_business_logic.get_user_management_list(self.current_user)
        if response.success:
            user_list = response.data
            self.load_data_treeview(user_list)
        else:
            messagebox.showerror(title="Error", message=response.message)
            self.mein_view.switch_frame("Login")

    def change_role_clicked(self):

        combobox_form = Window("Change Role","200x200")
        combobox_form.grid_rowconfigure(0, weight=1)
        combobox_form.grid_rowconfigure(1, weight=1)
        combobox_form.grid_columnconfigure(0, weight=1)
        combobox_label = Label(combobox_form,text="Select Role")
        combobox_label.grid(row=0,column=0,pady=10,padx=10)
        role_combobox = Combobox(combobox_form, values=["Admin", "Default User"], state="readonly")
        role_combobox.grid(row=1, column=0, pady=(0, 10), padx=10, sticky="we")

        def save_button_clicked():
            new_role = role_combobox.get()
            if new_role == "Admin":
               self.role = 1
            elif new_role == "Default User":
               self.role = 2
            self.id = int(self.user_treeview.selection()[0])
            self.user_business_logic.change_role(self.id,self.role)

            response = self.user_business_logic.get_user_management_list(self.current_user)
            if response.success:
                user_list = response.data
                self.load_data_treeview(user_list)
            else:
                messagebox.showerror(title="Error", message=response.message)
                self.mein_view.switch_frame("Login")

        save_button = Button(combobox_form, text="Save", command=save_button_clicked)
        save_button.grid(row=2, column=0, pady=(0, 10), padx=10)



    def search(self):
        term = self.search_entry.get()
        user_list = self.user_business_logic.search(term)
        self.load_data_treeview(user_list)

    def back_button_clicked(self):
        self.mein_view.switch_frame("Home")
        term = self.search_entry.get()
        self.search_entry.delete(0,len(term))


    def update_pagination_button(self,total_pages):

        if self.page_number>=total_pages:
            self.next_page_button.config(state="disabled")
        else:
             self.next_page_button.config(state="normal")






    def load_current_page(self):
        response = self.user_business_logic.get_paginated_users(self.current_user,self.page_number,self.page_size)
        if response.success:
            user_list = response.data
            total_page = self.user_business_logic.get_total_pages(self.page_size)
            self.load_data_treeview(user_list)
            self.update_pagination_button(total_page)
        else:
            messagebox.showerror(title="Error",message=response.message)
            self.mein_view.switch_frame("Login")


    def next_page(self):
        self.page_number+=1
        self.page_label.config(text=f"Page {self.page_number}")
        self.load_current_page()

    def previuse_page(self):
        if self.page_number>1:
            self.page_number-=1
            self.page_label.config(text=f"Page {self.page_number}")
            self.load_current_page()

    def manage_button(self,event):
        select_count = len(self.user_treeview.selection())
        if select_count>1:
            self.change_role_button.config(state="disabled")
        else:
            self.change_role_button.config(state="normal")













