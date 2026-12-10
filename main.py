def test_login(user, password):
    if user == "admin" and password == "1235":
        print("Login success")
    else:
        print("Login fail")

test_login("admin", "1235")
test_login("user", "0000")
