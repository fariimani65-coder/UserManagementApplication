#import CommonLayer.States.user_state
#from CommonLayer.Decorators.performance_decorator import performance_logger_decorator
from CommonLayer.Model.response import Response
from DataAccessLayer.user_data_access import UserDataAccess
import bcrypt
import sqlite3
from CommonLayer.Entities.user import User



class UserBusinessLogic:
    def __init__(self):
        self.user_data_access = UserDataAccess()

    def login(self,username,password):

        if len(username)<3 or len(password)<5:
            return Response(False, None, "Invalid username or password")

        user = self.user_data_access.get_user_by_username(username)

        if user and bcrypt.checkpw(password.encode(), user.password.encode()):
            match user.status:
                 case 0:
                     return Response(False, None, "Your account is deactived")

                 case 1:
                     return Response(True, user, None)
                    #CommonLayer.States.user_state.current_user_id = user.id

                 case 2:
                     return Response(False, None, "Your account is pending")

        else:
             return Response(False, None, "Invalid username or password(not found)")



    #@performance_logger_decorator("UserBusinessLayer")
    def register_user(self,first_name,last_name,username,password):
        if len(first_name)<3:
            return Response(False,None,"Invalid firstname")
        if len(last_name)<3:
            return Response(False,None,"Invalid lastname")
        if len(username)<3:
            return Response(False,None,"Invalid username")
        if len(password)<3:
            return Response(False,None,"Invalid password")

        password_hash = bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()

        try:
            self.user_data_access.insert_user(first_name, last_name, username, password_hash,2,2)
            return Response(True,None,"Register Successfully")
        except sqlite3.IntegrityError:
            return Response(False,None,"Username Exist")

    def get_user_management_list(self,current_user):

        if current_user.role_id == 1:

           user_list = self.user_data_access.get_user_list()
           return Response(True,user_list,None)
        else:
            return Response(False,None,"Access denied")

    #@performance_logger_decorator
    def active_user(self,id_list):
        for id in id_list:
            self.user_data_access.update_status(id,1)

    def deactive_user(self,id_list):
        for id in id_list:
            self.user_data_access.update_status(id,0)

    def pending_user(self,id_list):
        for id in id_list:
            self.user_data_access.update_status(id,2)

    def change_role(self,id,role):

        self.user_data_access.update_role(id,role)

    def search(self,term):
        user_list = self.user_data_access.search(term)
        return user_list

    def get_paginated_users(self,current_user,page_number,page_size):
        if current_user.role_id == 1:
            offset = (page_number - 1) * page_size
            user_list = self.user_data_access.get_paginated_users(current_user.role_id,page_size,offset)
            return Response(True,user_list,None)
        else:
            return Response(False,None,"Access denied")

    def get_total_pages(self,page_size):
        total_users = self.user_data_access.get_total_users()
        total_pages = (len(total_users) + page_size - 1) // page_size
        return total_pages