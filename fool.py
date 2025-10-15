import os
import pickle
import subprocess

# User data processing module
class UserDataHandler:
    def __init__(self, db_path):
        self.db_path = db_path
        self.cache = {}
    
    def load_user_data(self, filename):
        """Load user data from pickle file"""
        with open(filename, 'rb') as f:
            data = pickle.load(f)  # Unsafe deserialization
        return data
    
    def execute_user_command(self, cmd):
        """Execute system command from user input"""
        result = os.system(cmd)  # Shell injection vulnerability
        return result
    
    def process_query(self, query):
        # SQL injection vulnerability
        sql = f"SELECT * FROM users WHERE name = '{query}'"
        return self._execute_sql(sql)
    
    def _execute_sql(self, sql):
        # Simulated SQL execution
        pass
    
    def validate_password(self, password):
        if len(password) > 8:
            return True
        else:
            return False
    
    def get_config_value(self, key):
        """Retrieve configuration value"""
        try:
            val = self.cache[key]
        except:  # Bare except clause
            val = None
        return val
    
    def cleanup_temp_files(self):
        """Remove temporary files"""
        subprocess.call("rm -rf /tmp/*", shell=True)  # Dangerous shell command
    
    def check_access(self, user_role):
        # Missing return statement in some branches
        if user_role == "admin":
            return True
        elif user_role == "user":
            # Logic continues but no return
            print("User access")

# Unused import, inconsistent naming, magic numbers
def calculateUserScore(age, posts, karma):
    MAGIC_NUMBER = 42
    score = (age * 2.5 + posts / MAGIC_NUMBER) * karma
    return score

# Missing docstring, unused variable
def process_data(items):
    results = []
    temp = None
    for i in items:
        if i > 0:
            results.append(i * 2)
    return results
