class SocialMediaProfile:
    def __init__(self, username):
        self.username = username
        self.posts = []

    def add_post(self, content):
        self.posts.append(content)
        print(f"{self.username} added a new post: {content}")
    def display_timeline(self):
        print(self.username)
        for i, post in enumerate(self.posts, start=1):
            print(f"{i}. {post}")

def main():
    uzytkownik1=SocialMediaProfile('johndoe')
    uzytkownik1.add_post('Hello, world!')
    uzytkownik1.add_post('Had a great day at the park!')
    uzytkownik1.add_post("What's up, Natalie? How are you?")
    uzytkownik1.display_timeline()

if __name__ == '__main__':
    main()



