username = True
password = True
active = True
is_admin = False


if (
    ((username and password) and active) or is_admin
):
    print("Acess The Website ✅")
else:
    print("You not acess the website ❌")