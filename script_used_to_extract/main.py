import os
import re
import time
import requests
from dotenv import load_dotenv
# Make sure to set LEETCODE_SESSION and CSRFTOKEN in .env file before running
load_dotenv()
LEETCODE_SESSION = os.getenv("LEETCODE_SESSION")
CSRFTOKEN = os.getenv("CSRFTOKEN")
BASE_DIR = "leetcode"
HEADERS = {
    "User-Agent": "Mozilla/5.0",
    "Referer": "https://leetcode.com",
    "Origin": "https://leetcode.com",
    "x-csrftoken": CSRFTOKEN,
    "Accept": "application/json",
    "Connection": "keep-alive",
}
COOKIES = {
    "LEETCODE_SESSION": LEETCODE_SESSION,
    "csrftoken": CSRFTOKEN,
}
LANG_EXTENSIONS = {
    "python": ".py",
    "python3": ".py",
    "cpp": ".cpp",
    "java": ".java",
    "c": ".c",
    "csharp": ".cs",
    "javascript": ".js",
    "typescript": ".ts",
    "golang": ".go",
    "rust": ".rs",
    "kotlin": ".kt",
    "swift": ".swift",
    "ruby": ".rb",
    "scala": ".scala",
    "php": ".php",
    "bash":".sh"
}
def slugify(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9]+", "-", text)
    return text.strip("-")
DETAIL_QUERY = """
query submissionDetails($submissionId: Int!) {
  submissionDetails(submissionId: $submissionId) {
    code
  }
}
"""
QUESTION_QUERY = """
query selectProblem($titleSlug: String!) {
  question(titleSlug: $titleSlug) {
    questionFrontendId
  }
}
"""
def graphql_request(query, variables):
    while True:
        response = requests.post(
            "https://leetcode.com/graphql/",
            json={
                "query": query,
                "variables": variables,
            },
            headers=HEADERS,
            cookies=COOKIES,
        )
        if response.status_code == 403:
            print("GraphQL rate limited sleeping for 10s...")
            time.sleep(10)
            continue
        response.raise_for_status()
        return response.json()
accepted_latest = {}
offset = 0
limit = 20
print("Fetching submissions...")
while True:
    while True:
        response = requests.get(
            f"https://leetcode.com/api/submissions/?offset={offset}&limit={limit}",
            headers=HEADERS,
            cookies=COOKIES,
        )
        if response.status_code == 403:
            print("Rate limited sleeping for 10s...")
            time.sleep(10)
            continue
        response.raise_for_status()
        break
    data = response.json()
    submissions = data["submissions_dump"]
    if not submissions:
        break
    for sub in submissions:
        if sub["status_display"] != "Accepted":
            continue
        slug = sub["title_slug"]
        if slug not in accepted_latest:
            accepted_latest[slug] = {
                "id": sub["id"],
                "title": sub["title"],
                "titleSlug": slug,
                "lang": sub["lang"],
            }
    print(f"Collected {len(accepted_latest)} problems")
    offset += limit
    time.sleep(1.5)
print(f"\nFound {len(accepted_latest)} solved problems")
os.makedirs(BASE_DIR, exist_ok=True)
for sub in accepted_latest.values():
    try:
        submission_id = int(sub["id"])
        detail = graphql_request(
            DETAIL_QUERY,
            {
                "submissionId": submission_id,
            },
        )
        details = detail["data"]["submissionDetails"]
        if not details:
            print(f"Skipped {sub['title']} (no details)")
            continue
        code = details["code"]
        qdata = graphql_request(
            QUESTION_QUERY,
            {
                "titleSlug": sub["titleSlug"],
            },
        )
        question_id = qdata["data"]["question"]["questionFrontendId"]
        lang = sub["lang"].lower()
        ext = LANG_EXTENSIONS.get(lang, ".txt")
        folder_name = (
            f"{int(question_id):04d}-"
            f"{slugify(sub['title'])}"
        )
        folder_path = os.path.join(BASE_DIR, folder_name)
        os.makedirs(folder_path, exist_ok=True)
        file_path = os.path.join(
            folder_path,
            f"solution{ext}"
        )
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(code)
        print(f"Saved {folder_name}")
        time.sleep(1)
    except Exception as e:
        print(f"Failed {sub['title']} -> {e}")
print("done")