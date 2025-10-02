# Copyright (c) 2025 davidloyo
# Licensed under the MIT License. See LICENSE file for details.

# imports
import os
import requests
from dotenv import load_dotenv
from bs4 import BeautifulSoup
import google.generativeai as genai
from google.generativeai import types
from selenium import webdriver
import time

# Define the Website class
class Website:
    def __init__(self, url):
        self.url = url
        try: # if Selenium fails, fall back to requests
            driver = webdriver.Chrome() #Initialize the Chrome driver. Make sure you have the ChromeDriver installed and it's in your PATH.
            driver.get(url)
            # Scroll to the bottom to load dynamic content
            last_height = driver.execute_script("return document.body.scrollHeight")
            while True:
                driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
                time.sleep(2)
                new_height = driver.execute_script("return document.body.scrollHeight")
                if new_height == last_height:
                    break
                last_height = new_height
            html = driver.page_source
            driver.quit()
        except Exception as e:
            print(f"Selenium error: {e}\nFalling back to requests.")
            try: # If requests fails, return empty content
                headers = {
                    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36'
                }
                response = requests.get(url, headers=headers)
                html = response.text
            except Exception as e2:
                print(f"Requests error: {e2}")
                html = ''
        # Process the page content
        soup = BeautifulSoup(html, 'html.parser') if html else None
        self.title = soup.title.string if soup and soup.title else "No title found"
        if soup and soup.body:
            for irrelevant in soup.body(["script", "style", "img", "input"]):
                irrelevant.decompose()
            self.text = soup.body.get_text(separator="\n", strip=True)
        else:
            self.text = ''

# Define prompts
system_prompt = """You are a world class summarization engine. You will be provided with the title and text content of a website. Your task is to generate a concise and informative summary of the website's content. The summary should capture the main points and essence of the content, making it easy for readers to understand what the website is about without having to read the entire text. This apply for conventional websites, articles, books or news portals."""
def user_prompt_for(website):
    user_prompt = f"You are looking at a website titled {website.title}"
    user_prompt += "\nThe contents of this website is as follows; please include the title and provide a short summary of this website in markdown. If it includes news or announcements, then summarize these too.\n\n"
    user_prompt += website.text
    return user_prompt

# Load environment variables in a file called .env
load_dotenv(override=True)
api_key = os.getenv('GEMINI_API_KEY')

# Check the key
if not api_key:
    api_key = input("No API key was found. Please input it here or set it in a .env file as GEMINI_API_KEY: ")
elif api_key.strip() != api_key:
    print("An API key was found, but it looks like it might have space or tab characters at the start or end - please remove them - see troubleshooting notebook")
else:
    print("API key found and looks good so far!")

# Create the client
genai.configure(api_key=api_key)

# Send a message to Gemini for testing connection
model = genai.GenerativeModel(
    'gemini-2.5-flash', system_instruction=system_prompt
    ) # You can change the model here if needed and system_instruction is optional. 
message = "Hello, Gemini! Are you ready to help me?"
response = model.generate_content(message)
print(f"A message was sent to Gemini to confirm its connection. This is its response: {response.text}")

# Some websites need you to use proper headers when fetching them:
headers = {
 "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/117.0.0.0 Safari/537.36"
}

# Function to summarize a website given its URL
def summarize(url):
    website = Website(url)
    prompt = user_prompt_for(website)
    response = model.generate_content(
        prompt,
        generation_config={"temperature": 0.2} # You can change the temperature for more or less creativity
        )
    return response.text

# Direct execution
if __name__ == "__main__":
    url = input("Enter the website URL to summarize: ")
    summary = summarize(url)
    print("\nSummary:\n")
    print(summary)


#TODO: Add to the pipeline the option to obtaint automatically the URL from a database and iterate over multiple URLs until all are summarized.