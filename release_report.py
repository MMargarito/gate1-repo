import httpx
from csv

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
        

def transform(data_list):

    # return {"tag_name": data_list[0]["tag_name"],
    #         "name": data_list[0]["name"]
    #         "published": }
    pass

def csv_write():
    pass



def main():
    parsed_list = parser("repos.txt")
    fetched_list = fetch(parsed_list)
    print(fetched_list[0]["tag_name"])

if __name__ == "__main__":
    main()
