import os
import argparse
import json
import sys
from dotenv import load_dotenv
from openai import OpenAI
from prompts import system_prompt
from call_function import available_functions, call_function

load_dotenv()
api_key = os.environ.get("OPENROUTER_API_KEY")

if not api_key:
    raise RuntimeError("environment variable not found")

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=api_key,
)

parser = argparse.ArgumentParser(description="Chatbot")
parser.add_argument("user_prompt", type=str, help="Your prompt")
parser.add_argument("--verbose", action="store_true", help="Enable verbose output")
args = parser.parse_args()

messages = [
    {"role":"system", "content": system_prompt},
    {"role": "user", "content": args.user_prompt,},
]

for _ in range(20):
    response = client.chat.completions.create(model="openrouter/free", messages=messages, 
                                            temperature=0, tools=available_functions)

    if not response.usage:
        raise RuntimeError("openrouter resquest failed")

    message = response.choices[0].message
    messages.append(message)
    if message.tool_calls:
        for tool_call in message.tool_calls:
            function_args = json.loads(tool_call.function.arguments or "{}")
            result_message = call_function(tool_call, args.verbose)

            if result_message["content"] == None:
                raise Exception("no content returned")
            
            messages.append(result_message)

            if args.verbose:
                print(f"-> {result_message['content']}")
    else:
        if args.verbose:
            print(f"User prompt: {args.user_prompt}")
            print(f" Prompt tokens: {response.usage.prompt_tokens} \n Response tokens: {response.usage.completion_tokens}")
        print(response.choices[0].message.content)
        break
else:
    print("Reached max attempts without finishing")
    sys.exit(1)