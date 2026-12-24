# FAQ Chatbot

A simple Streamlit FAQ chatbot that looks up answers in `faq.json`. It does
not use an AI model or paid API.

## Run locally

1. Install Python 3.
2. Open this folder in a terminal.
3. Install the app dependency:

   ```text
   python -m pip install -r requirements.txt
   ```

4. Start the app:

   ```text
   python -m streamlit run chatbot.py
   ```

5. Open the local URL printed in the terminal.

## Deploy with Streamlit Community Cloud

1. Push this project to a GitHub repository.
2. In Streamlit Community Cloud, choose **Create app** and select the
   repository and branch.
3. Set the app's main file to `chatbot.py`.
4. Deploy. Streamlit Community Cloud installs the package listed in
   `requirements.txt`.
