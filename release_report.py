import httpx
import  csv
from datetime import datetime  
from pathlib import Path

path = f"{Path(__file__).resolve().parent}/releases.csv"

def parse_line(line:str) -> dict[str, str]:
    owner, repo = line.strip().split("/")
    return {
        "owner": owner,
        "repo": repo
    }

def parser(txt:str) -> list[dict[str, str]]:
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



def fetch(parsed_list: list[dict[str, str]]):
    data_list = []
    try:
        for item in parsed_list:
            url = f"https://api.github.com/repos/{item["owner"]}/{item["repo"]}/releases?per_page=5"
            response = httpx.get(url, timeout=10)

            response.raise_for_status()
            data = response.json()
            data_list.append(data)
    except httpx.HTTPStatusError as e:
        print(f"Error: {e}")

        
    return data_list
        

def transform(data_list, date):

    t_dict_list = []

    for j in data_list:

        for data in j:
            t_dict = {}

            if data["draft"] == False:

                t_dict["repo"] = data["id"]

                t_dict["tag"] = data["tag_name"]
                
                if data["name"] == None or data["name"] == "":
                    t_dict["name"] = data["tag_name"]
                else:
                    t_dict["name"] = data["name"]

                dt = datetime.fromisoformat(data["published_at"]).date()
                dt_date = datetime.fromisoformat(date).date()
            
                
                formatted_date = dt.strftime("%Y-%m-%d")
            
                t_dict["published"] = formatted_date
                t_dict["prerelease"] = data["prerelease"]
                t_dict["age_days"] = (dt_date - dt).days

            else:
                continue

        t_dict_list.append(t_dict)

    return t_dict_list

    

def csv_write(transformed_list) -> None:
    fieldnames = ["repo", "tag", "name", "published", "prerelease", "age_days"]

    try:
        with open(path, mode="w", newline="") as release_csv:
            writer = csv.DictWriter(release_csv, fieldnames=fieldnames)
            writer.writeheader()

            for releases in transformed_list:
                writer.writerow(releases)

    except FileNotFoundError:
        print(f"Error: The directory path for '{path}' is invalid or could not be found")

    except (ValueError, TypeError) as e:
        print(f"Data structure error (check dictionary keys and row types): {e}")
    
    except OSError as e:
        print(f"Operating System Error: {e}")


    

    


def main():
    parsed_list = parser("repos.txt")
    
    fetched_list = fetch(parsed_list)

    transformed_list = transform(fetched_list, "2026-12-22")

    csv_write(transformed_list)



if __name__ == "__main__":
    main()
