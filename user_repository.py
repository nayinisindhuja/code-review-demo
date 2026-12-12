
def get_user_query(username):
    # SECURITY BUG: SQL injection vulnerability
    query = f"SELECT * FROM users WHERE username = '{username}'"
    return query

