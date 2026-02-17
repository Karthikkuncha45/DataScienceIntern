import praw
import openpyxl
from openpyxl import Workbook


reddit = praw.Reddit(
    client_id = 'xuSzzlasxFIiLL61DJ8mlQ',
client_secret = '26TeLo-8Yyrc5U0Dof-ArD3VUM-Ftg',
user_agent = 'Healthcare Data App by Ok_Position2904'
)


subreddit_name = input("enter the subreddit name:")  
subreddit = reddit.subreddit(subreddit_name)


try:
    workbook = openpyxl.load_workbook('reddit_posts.xlsx')
    sheet = workbook.active
except FileNotFoundError:
    workbook = Workbook()
    sheet = workbook.active
    sheet.append(['Title', 'Score', 'ID', 'Subreddit', 'URL', 'Num_comments', 'Created'])


collected_ids = set()

#streaming 
try:
    for post in subreddit.stream.submissions(skip_existing=True):
        if post.id not in collected_ids:
            # Collecting data
            sheet.append([post.title, post.score, post.id, post.subreddit.display_name, post.url, post.num_comments, post.created_utc])
            print(f"Collected: {post.title}")
            collected_ids.add(post.id)  

            # Saving data
            workbook.save('reddit_posts22.xlsx')
            print("Data saved to reddit_posts.xlsx")
 
except Exception as e:
    print(f"An error occurred: {e}")
