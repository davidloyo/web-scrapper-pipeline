
# Web Scrapper Pipeline

This project is a pipeline to summarize the content of any website using Selenium, BeautifulSoup, and Gemini (Google Generative AI). Future improvements may include summarizing multiple URLs automatically from a database, which could be useful for sales lead qualification or competitor analysis.

Additionally, the tool could be enhanced to review different routes of a website, so the summary is not limited to the information from the main URL only.

## What does it do?
- Prompts the user for a URL.
- Extracts the website content using Selenium (automated browser).
- If Selenium fails, it tries to extract the content using `requests` and BeautifulSoup.
- Sends the extracted text to Gemini to get a summary using the modern `google-generativeai` API.
- Prints the summary in the console.

## Requirements
Before running the script, you must install the following dependencies:

- Python 3.8+
- selenium
- beautifulsoup4
- requests
- python-dotenv
- google-generativeai

## Installing dependencies
Open a terminal in your project folder and run:

```
python -m pip install selenium beautifulsoup4 requests python-dotenv google-generativeai
```
If you use conda, activate your environment before installing:
```
conda activate your_env
python -m pip install selenium beautifulsoup4 requests python-dotenv google-generativeai
```

## API Key configuration
You need a Gemini API Key. Create a `.env` file in the project root with the following content:

```
GEMINI_API_KEY=your_api_key_here
```

## Running the script
In the terminal, run:

```
python Web_scrapper.py
```

The program will prompt for a URL and display the summary.

## Using the modern Google Generative AI API
- The script uses `google-generativeai` with the recommended configuration:
	- Configure the API Key with `genai.configure(api_key=...)`
	- Create the model with `genai.GenerativeModel('gemini-2.5-flash', system_instruction=system_prompt)`
	- You can adjust parameters like `temperature` using the `generation_config` argument in the `generate_content` function:
	```python
	response = model.generate_content(prompt, generation_config={"temperature": 0.7})
	```

## Notes
- If Selenium cannot extract the content (e.g., the website is down or there are browser issues), the script will try to use `requests` and BeautifulSoup.
- To use Selenium, you need to have Chrome and the ChromeDriver compatible with your Chrome version installed. Download it from: https://chromedriver.chromium.org/downloads
- If you have issues with the driver, check the Selenium documentation and make sure the ChromeDriver executable is in your PATH.
- If you have multiple Python environments, install the dependencies in the environment you will use to run the script.


## Sharing
You can share this project with your friends. Include this README so other users know how to install and run the program.

## License
This project is licensed under the MIT License. You are free to use, modify, and share it, but please keep the original author attribution.

Author: David Loyo (GitHub: @davidloyo)