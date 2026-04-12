class User:
    def __init__(self,id,firstname,lastname,username,password,status,role_id):
        self.id = id
        self.firstname = firstname
        self.lastname = lastname
        self.username = username
        self.password = password
        self.status = status
        self.role_id = role_id

    def update(self,new_firstname,new_lastname,new_username,new_password,new_status,new_role_id):
        self.firstname = new_firstname
        self.lastname = new_lastname
        self.username = new_username
        self.password = new_password
        self.status = new_status
        self.role_id = new_role_id

    def get_fullname(self):
        return f"{self.firstname} {self.lastname}"

    def get_role(self):
        if self.role_id == 1:
            return "Admin"
        elif self.role_id == 2:
            return "Default User"

    def get_status(self):
        if self.status == 0:
            return "Deactive"
        elif self.status == 1:
            return "Active"
        elif self.status == 2:
            return "Pending"
# Manage attributes
    #@property
    #def firstname(self):
    #    return self._firstname

    #@firstname.setter
    #def firstname(self, new_value):
    #    if not isinstance(new_value, str) or len(new_value) < 3:
    #        raise ValueError("Invalid value for firstname")

    #    self._firstname = new_value

    #@property
    #def lastname(self):
    #    return self._lastname

    #@lastname.setter
    #def lastname(self, new_value):
    #    if not isinstance(new_value, str) or len(new_value) < 3:
    #        raise ValueError("Invalid value for lastname")

    #    self._lastname = new_value

    #@property
    #def username(self):
    #    return self._username

    #@username.setter
    #def username(self, new_value):
    #    if not isinstance(new_value,str) or len(new_value) < 3:
    #        raise ValueError("Invalid value for username")

    #    self._username = new_value

    #@property
    #def password(self):
    #    return self._password

    #@password.setter
    #def password(self, new_value):
    #    if not isinstance(new_value,str) or len(new_value) < 4:
    #        raise ValueError("Invalid value for password")

    #    self._password = new_value