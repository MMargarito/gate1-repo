import httpx
import  csv
from datetime import datetime  

def parse_line(line):
    owner, repo = line.strip().split("/")
    return {
        "owner": owner,
        "repo": repo
    }

def parser(txt):
    or_list = []

    with open(txt, mode="r") as t:
        for line in t:
            if "#" in line:
                continue
            elif line.strip() == "":
                continue
            else:
                or_list.append(parse_line(line))

    return or_list



def fetch(parsed_list):
    try:
        for item in parsed_list:
            url = f"https://api.github.com/repos/{item["owner"]}/{item["repo"]}/releases?per_page=5"
            response = httpx.get(url, timeout=10)

            response.raise_for_status()
    except httpx.HTTPStatusError as e:
        print(f"Error: {e}")

    data = response.json()
    return data
        

def transform(data_list, date):

    t_dict = {}

    for data in data_list:

        t_dict["tag_name"] = data["tag_name"]
        
        if data["name"] == None:
            t_dict["name"] = data["tag_name"]
        else:
            t_dict["name"] = data["name"]

        dt = datetime.fromisoformat(data["published_at"]).date()
        dt_date = datetime.fromisoformat(date).date()
       
        
        formatted_date = dt.strftime("%Y-%m-%d")
       
        t_dict["published"] = formatted_date
        t_dict["prerelease"] = data["prerelease"]
        t_dict["age_days"] = dt - dt_date

    return t_dict
    

def csv_write():
    fieldnames = ["repo", "tag", "name", "published", "prerelease", "age_days"]
    


def main():
    parsed_list = parser("repos.txt")
    fetched_list = fetch(parsed_list)
    print(transform(fetched_list, "2026-12-22"))

if __name__ == "__main__":
    main()
