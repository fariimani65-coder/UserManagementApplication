import sqlite3
from . import sqlite_database_name
from CommonLayer.Entities.user import User




class UserDataAccess:

    def get_user_by_username(self, username):
        with sqlite3.connect(sqlite_database_name) as connection:
            cursor = connection.cursor()
            cursor.execute("""
        SELECT id,
               first_name,
               last_name,
               username,
               password,
               status,
               role_id
          FROM User
          WHERE username = ?""", (username,))

        data = cursor.fetchone()
        if data:
            return User(data[0], data[1], data[2], data[3], data[4], data[5], data[6])


    def insert_user(self,first_name,last_name,username,password,status,role_id):
        with sqlite3.connect(sqlite_database_name) as connection:
            cursor = connection.cursor()
            cursor.execute("""
               INSERT INTO User (
                     first_name,
                     last_name,
                     username,
                     password,
                     status,
                     role_id
                 )
                 VALUES (?, ?, ?, ?, ?, ?);""",
                 (first_name, last_name, username, password, status, role_id))

            connection.commit()

    def get_user_list(self):
        user_list = []
        with sqlite3.connect(sqlite_database_name) as connection:
            cursor = connection.cursor()
            cursor.execute("""
            SELECT id,
                   first_name,
                   last_name,
                   username,
                   status,
                   role_id
            FROM   User
            WHERE  role_id != 1""")
            data_list = cursor.fetchall()
            for data in data_list:
                user = User(data[0],data[1],data[2],data[3],None,data[4],data[5])
                user_list.append(user)
        return user_list

    def update_status(self,user_id,new_status):
        with sqlite3.connect(sqlite_database_name) as connection:
            cursor = connection.cursor()
            cursor.execute("""
            UPDATE User
            SET status = ?
            WHERE id = ?""", (new_status, user_id))
            connection.commit()

    def update_role(self,user_id,new_role):
        with sqlite3.connect(sqlite_database_name) as connection:
             cursor = connection.cursor()
             cursor.execute("""
             UPDATE User
             SET role_id = ?
             WHERE id = ?""", (new_role, user_id))
             connection.commit()

    def search(self,term):
        user_list = []
        with sqlite3.connect(sqlite_database_name) as connection:
            cursor = connection.cursor()
            search_term = f"%{term}%"
            cursor.execute("""
            SELECT id,
                   first_name,
                   last_name,
                   username,
                   status,
                   role_id
            FROM   User
            WHERE  first_name LIKE ?
            OR     last_name LIKE ?
            OR     username LIKE ?""", (search_term, search_term, search_term))

            data_list = cursor.fetchall()
            for data in data_list:
                user = User(data[0],data[1],data[2],data[3],None,data[4],data[5])
                user_list.append(user)

        return user_list

    def get_paginated_users(self,current_user_id,limit,offset):
        user_list = []
        with sqlite3.connect(sqlite_database_name) as connection:
            cursor = connection.cursor()
            cursor.execute("""
            SELECT id,
                   first_name,
                   last_name,
                   username,
                   status,
                   role_id
            FROM   User
            WHERE  id != ?
            LIMIT  ?
            OFFSET ?""", (current_user_id, limit, offset))
            data_list = cursor.fetchall()
            for data in data_list:
                user = User(data[0],data[1],data[2],data[3],None,data[4],data[5])
                user_list.append(user)
        return user_list

    def get_total_users(self):
        with sqlite3.connect(sqlite_database_name) as connection:
            cursor = connection.cursor()
            cursor.execute("""
            SELECT COUNT(*)
            FROM USER""")
            total_users = cursor.fetchall()
            return total_users
