#displaying name , role, skill and contact email of a person using class and object

class Profile:
    def __init__(self, name, role, skill, contact_email, project, location):
        self.name = name
        self.role = role
        self.skill = skill
        self.contact_email = contact_email
        self.project = project
        self.location = location
    
    def profile_display(self):
        print(f"Name :{self.name}")
        print(f"Role:{self.role}")
        for s in self.skill:
            print(f"SKill: {s}")
        print(f"Contact Email:{self.contact_email}")
        for p in self.project:
            print(f"Project={p}")
        print(f"Location :{self.location}")
    
    def add_project (self, new_project):
        self.project.append(new_project)
        print(f"Added project: {new_project}")

    def add_skill(self, new_skill):
        self.skill.append(new_skill)
        print(f"Added Skill:{new_skill}")

profile1 = Profile("Jemmy", "SE",["AWS","Docker","Kubernetes"],"jemmy@gmail.com",["AI","data"],"Kathmandu")

profile1.profile_display()