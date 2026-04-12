import time
from datetime import datetime
import sqlite3
#import CommonLayer.States.user_state



#def performance_logger_decorator(mein_function):
#    def wrapper(*args,**kwargs):
#        function_name = mein_function.__name__
#        call_datetime = datetime.now()
#        start_time = time.time()
#        output = mein_function(*args,**kwargs)
#        end_time = time.time()
#        execute_time = end_time - start_time



#        with sqlite3.connect("UserManagement.db") as connection:
#             cursor = connection.cursor()
#             cursor.execute(f"""
#             Insert INTO PerformanceLogger(function_name,execution_time,call_datetime)
#             Values                       ('{function_name}',{execute_time},'{call_datetime}')""")

#             connection.commit()

#        return output

#    return wrapper
#Using class name for decorator:3
#def performance_logger_decorator(class_name):
#    def decorator(mein_function):
#        def wrapper(*args,**kwargs):
#            function_name = mein_function.__name__
#            call_datetime = datetime.now()
#            start_time = time.time()
#            output = mein_function(*args,**kwargs)
#            end_time = time.time()
#            #user_id = CommonLayer.States.user_state.current_user_id
#            execute_time = end_time - start_time



#            with sqlite3.connect("UserManagement.db") as connection:
#                 cursor = connection.cursor()
#                 cursor.execute(f"""
#                 Insert INTO PerformanceLogger(function_name,execution_time,call_datetime,class_name)
#                 Values                       ('{function_name}',{execute_time},'{call_datetime}','{class_name}')""")
#
#                 connection.commit()
#
#            return output

#        return wrapper
#    return decorator