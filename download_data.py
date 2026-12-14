"""Download the Fieldnote dataset into the data/ folder.

Run it once:   python download_data.py

3 companies x 3 files = 9 files (about 250 MB, most of it is audio).
Files that are already downloaded are skipped, so you can run it again safely.
Uses only the Python standard library: nothing to install.
"""
from pathlib import Path
from urllib.request import Request, urlopen

AUDIO = "https://raw.githubusercontent.com/revdotcom/speech-datasets/main/earnings21/media/"

FILES = {
    # American Express, Q3 2020
    "amex_q3_2020_slides.pdf": "https://s26.q4cdn.com/747928648/files/doc_financials/2020/q3/3d6d35d0-597c-34c6-8bff-8115987ee22c.pdf",
    "amex_q3_2020_10q.pdf": "https://s26.q4cdn.com/747928648/files/doc_financials/2020/q3/aec24047-7ba7-4e21-aa10-1c38ff5b4707.pdf",
    "amex_q3_2020_call.mp3": AUDIO + "4374910.mp3",
    # Travelers, Q2 2020
    "travelers_q2_2020_slides.pdf": "https://s26.q4cdn.com/410417801/files/doc_financials/quarterly_results/2020/q2/ed012ea5-616a-7a4a-3a04-38a1ef782740.pdf",
    "travelers_q2_2020_10q.pdf": "https://s26.q4cdn.com/410417801/files/doc_financials/quarterly_results/2020/q2/783b4336-e78f-fb25-fb25-2b2ee749a9a2.pdf",
    "travelers_q2_2020_call.mp3": AUDIO + "4360366.mp3",
    # Danaher, Q1 2020
    "danaher_q1_2020_slides.pdf": "https://investors.danaher.com/image/1Q2020+Danaher+Earnings+Presentation.pdf",
    "danaher_q1_2020_10q.pdf": "https://investors.danaher.com/image/DHR+10-Q+2020+05-06.pdf",
    "danaher_q1_2020_call.mp3": AUDIO + "4344338.mp3",
}

DATA = Path("data")


def download(name: str, url: str) -> None:
    target = DATA / name
    if target.exists() and target.stat().st_size > 0:
        print(f"skip   {name} (already here)")
        return
    print(f"get    {name} ...", end=" ", flush=True)
    # Some company websites refuse requests that do not look like a browser.
    req = Request(url, headers={"User-Agent": "Mozilla/5.0"})
    with urlopen(req, timeout=120) as resp:
        target.write_bytes(resp.read())
    print(f"{target.stat().st_size / 1_000_000:.1f} MB")


if __name__ == "__main__":
    DATA.mkdir(exist_ok=True)
    failed = []
    for name, url in FILES.items():
        try:
            download(name, url)
        except Exception as e:  # keep going, report at the end
            print(f"FAILED ({e})")
            failed.append((name, url))
    if failed:
        print("\nThese failed. Open the link in your browser and save the file in data/ with this name:")
        for name, url in failed:
            print(f"  {name}\n    {url}")
    else:
        print("\nDone: all 9 files are in data/")
