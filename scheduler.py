import random
import datetime

FILE = "posts.txt"


def schedule_post():

    content = input("Enter post content: ")
    platform = input("Enter platform (Instagram/Facebook/Twitter): ")
    time = input("Enter schedule time (HH:MM): ")

    post = f"{platform}|{content}|{time}|Scheduled|0|0|0\n"

    with open(FILE, "a") as f:
        f.write(post)

    print("Post scheduled successfully!")


def publish_posts():

    try:
        with open(FILE, "r") as f:
            posts = f.readlines()
    except:
        posts = []

    new_posts = []

    current_time = datetime.datetime.now().strftime("%H:%M")

    for post in posts:

        data = post.strip().split("|")

        platform, content, time, status, likes, comments, shares = data

        if status == "Scheduled" and time <= current_time:

            likes = random.randint(50, 200)
            comments = random.randint(10, 50)
            shares = random.randint(5, 30)

            status = "Published"

        new_posts.append(f"{platform}|{content}|{time}|{status}|{likes}|{comments}|{shares}\n")

    with open(FILE, "w") as f:
        f.writelines(new_posts)

    print("Posts checked and published if time reached.")


def analytics():

    try:
        with open(FILE, "r") as f:
            posts = f.readlines()
    except:
        print("No posts found.")
        return

    total_likes = 0
    total_comments = 0
    total_shares = 0

    platform_stats = {}

    print("\nPost Performance\n")

    for post in posts:

        data = post.strip().split("|")

        platform, content, time, status, likes, comments, shares = data

        likes = int(likes)
        comments = int(comments)
        shares = int(shares)

        print("Platform:", platform)
        print("Content:", content)
        print("Scheduled Time:", time)
        print("Status:", status)
        print("Likes:", likes)
        print("Comments:", comments)
        print("Shares:", shares)
        print("---------------------")

        total_likes += likes
        total_comments += comments
        total_shares += shares

        if platform not in platform_stats:
            platform_stats[platform] = 0

        platform_stats[platform] += likes

    print("\nOverall Analytics")
    print("Total Likes:", total_likes)
    print("Total Comments:", total_comments)
    print("Total Shares:", total_shares)

    print("\nPlatform Performance")

    for p in platform_stats:
        print(p, ":", platform_stats[p], "likes")


while True:

    print("\nSOCIAL MEDIA CONTENT SCHEDULER")
    print("1 Schedule Post")
    print("2 Publish Posts")
    print("3 View Analytics")
    print("4 Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        schedule_post()

    elif choice == "2":
        publish_posts()

    elif choice == "3":
        analytics()

    elif choice == "4":
        break