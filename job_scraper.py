import sys
import requests
from bs4 import BeautifulSoup
import pandas as pd

def scrape_page(page_number, job_title_input):
    url = f"https://jobs.bdjobs.com/jobsearch.asp?page={page_number}"
    response = requests.get(url, timeout=10)
    soup = BeautifulSoup(response.text, 'html.parser')
    job_elements = soup.find_all('a', onclick=True)
    
    job_data = []
    for job in job_elements:
        job_title = job.text.strip()
        job_url = job['href']
        if job_title_input in job_title.lower():
            job_data.append({'Job Title': job_title, 'URL': f"https://jobs.bdjobs.com{job_url}"})
    
    return job_data

def main():
    # Get the keyword and output file name from the command-line arguments
    job_title_input = sys.argv[1].lower()
    output_file = sys.argv[2]
    
    all_jobs = []
    max_pages = 100  # You can adjust this based on how many pages you want to scrape
    
    for page_number in range(1, max_pages + 1):
        job_data = scrape_page(page_number, job_title_input)
        if not job_data:
            break  # Stop if no jobs found on the current page
        all_jobs.extend(job_data)
    
    if all_jobs:
        df = pd.DataFrame(all_jobs)
        df.to_excel(output_file, index=False)
        print(f"Saved: '{output_file}'")
    else:
        print("No jobs found.")

if __name__ == "__main__":
    main()
