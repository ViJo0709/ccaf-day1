import re
import urllib.request

URL = "https://www.growwstacks.com"


def main():
    request = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0"})
    with urllib.request.urlopen(request) as response:
        status_code = response.status
        html = response.read().decode("utf-8", errors="replace")

    match = re.search(r"<title[^>]*>(.*?)</title>", html, re.IGNORECASE | re.DOTALL)
    title = match.group(1).strip() if match else "(no title found)"

    print(f"Status code: {status_code}")
    print(f"Page title: {title}")


if __name__ == "__main__":
    main()
