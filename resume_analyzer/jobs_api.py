import requests

def get_remote_jobs():

    url = "https://remotive.com/api/remote-jobs"

    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/138.0.0.0 Safari/537.36"
        )
    }

    try:

        response = requests.get(
            url,
            headers=headers,
            timeout=15
        )

        response.raise_for_status()

        data = response.json()

        jobs = data.get(
            "jobs",
            []
        )

        print(
            f"Successfully fetched {len(jobs)} jobs"
        )

        return jobs

    except Exception as e:

        print(
            "Jobs API Error:",
            e
        )

        return []