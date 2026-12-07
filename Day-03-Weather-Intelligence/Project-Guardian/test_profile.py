from user_profile import UserProfile

profile = UserProfile()

profile.update_profile(
    "Priyanshu",
    "Delhi",
    "Concise"
)

print("===== GUARDIAN USER PROFILE =====")

print("Name:", profile.get_name())
print("City:", profile.get_city())
print("Complete Profile:", profile.get_profile())