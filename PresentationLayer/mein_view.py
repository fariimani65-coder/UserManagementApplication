from PresentationLayer.Frames.register import RegisterFrame
from PresentationLayer.window import Window
from PresentationLayer.Frames.login import LoginFrame
from PresentationLayer.Frames.home import HomeFrame
from PresentationLayer.Frames.user_management import UserManagementFrame

class MeinView: # making coordinator
    def __init__(self):
        self.frames = {}
        self.window = Window("User Management Application","600x400")

        self.add_frame("UserManagement", UserManagementFrame(self.window, self))
        self.add_frame("Home",HomeFrame(self.window,self))
        self.add_frame("Register",RegisterFrame(self.window,self))
        self.add_frame("Login",LoginFrame(self.window,self))

        self.window.mainloop()


    def add_frame(self,name,frame):
        self.frames[name] = frame
        self.frames[name].grid(row=0,column=0,sticky="wesn")

    def switch_frame(self,frame_name):
        frame = self.frames[frame_name]
        frame.tkraise()
        return frame


