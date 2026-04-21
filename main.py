
import requests
from dotenv import load_dotenv
import os
load_dotenv()
OPEN_AI_API_KAY = os.getenv("OPEN_AI_API_KAY")
def generate_x_post(topic: str) -> str:
    prompt = f"""
     you are an expert in writing engaging and concise posts for X (formerly Twitter).
     Given the following user input, generate a post that is catchy, informative, and encourages engagement

     keep the post short and focused on the main idea. Use hashtags and emojis where appropriate to increase visibility and engagement.
     Here topic provided by user, which you need to use to generate the post: 
     <topic>
     {topic}
     </topic>
     """
    payload = {
        "model": "gpt-4o-mini",
        "input": prompt,
        # "max_tokens": 100
    }
    response = requests.post(
        "https://api.openai.com/v1/responses",
        json=payload,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {OPEN_AI_API_KAY}"
        }
        
    )

    response_text = response.json().get("output", [{}])[0].get("content", [{}])[0].get("text", "")
    return response_text
    #// call AI model to generate post content based on user input
    # use llm to generate post content based on user input
  


def main():
    # user input => llm proceeds => output on X platform
    usr_input = input("what should post be about? ")
    x_post = generate_x_post(usr_input)
    print(f"Generated X post: ")
    print(x_post)


if __name__ == "__main__":
    main()
    