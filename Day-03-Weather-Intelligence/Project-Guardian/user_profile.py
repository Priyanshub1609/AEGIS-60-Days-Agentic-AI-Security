
class UserProfile:

    def __init__(self):
        self.profile = {
            "name": "",
            "city": "",
            "preference": "Normal"
        }

    def update_profile(self, name, city, preference):

        self.profile["name"] = name
        self.profile["city"] = city
        self.profile["preference"] = preference

    def get_profile(self):

        return self.profile

    def get_name(self):

        return self.profile["name"]

    def get_city(self):

        return self.profile["city"]
