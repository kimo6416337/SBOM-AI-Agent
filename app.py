import os
import re
import time
from dotenv import load_dotenv
from google import genai
from google.genai import types
from PIL import Image
from tools import *
from system_instruction import gemini_system_instruction

load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Global chat history to store conversation messages (can be str or types.Content)
chat_history: list = []
# Maximum number of messages to keep in chat history
MAXIMUM_OF_CHAT_HISTORY: int = 50

def append_to_chat_history(message):
    """Append a message to chat history, maintaining the maximum size limit."""
    global chat_history, MAXIMUM_OF_CHAT_HISTORY
    chat_history.append(message)
    # Keep only the most recent messages if exceeding maximum
    if len(chat_history) > MAXIMUM_OF_CHAT_HISTORY:
        chat_history = chat_history[-MAXIMUM_OF_CHAT_HISTORY:]



def handle_command(command: str) -> bool:
    """
    Handle slash commands. Returns True if command was handled, False otherwise.
    
    Supported commands:
    - /clear : Clear chat history
    - /help  : Show available commands
    - /history : Show current chat history count
    """
    global chat_history
    
    # Parse command and arguments
    parts = command.strip().split(maxsplit=1)
    cmd = parts[0].lower()
    args = parts[1] if len(parts) > 1 else ""
    
    # Command handlers dictionary for easy extension
    command_handlers = {
        "/clear": cmd_clear,
        "/help": cmd_help,
        "/history": cmd_history,
    }
    
    if cmd in command_handlers:
        command_handlers[cmd](args)
        return True
    else:
        print(f"[Error] 未知的指令: {cmd}")
        print("輸入 /help 查看可用指令")
        return True  # Still return True to indicate it was a command attempt


def cmd_clear(args: str):
    """Clear chat history."""
    global chat_history
    old_count = len(chat_history)
    chat_history = []
    print(f"[Info] 已清除對話歷史 ({old_count} 條訊息)")


def cmd_help(args: str):
    """Show available commands."""
    print("=" * 40)
    print("可用指令:")
    print("  /clear   - 清除對話歷史")
    print("  /help    - 顯示可用指令")
    print("  /history - 顯示目前對話歷史數量")
    print("=" * 40)


def cmd_history(args: str):
    """Show current chat history count."""
    global chat_history, MAXIMUM_OF_CHAT_HISTORY
    print(f"[Info] 目前對話歷史: {len(chat_history)}/{MAXIMUM_OF_CHAT_HISTORY} 條訊息")


def main():
    print("=" * 60)
    print("SBOM Optimization Assistant")
    print("=" * 60)
    print("This assistant helps you optimize SBOM (Software Bill of Materials) files.")
    print("Please provide:")
    print("  1. SBOM JSON file path")
    print("  2. Project directory absolute path")
    print("-" * 60)
    print("Commands: /help for available commands")
    print("=" * 60)
    print()

    while True:
        user_prompt = input("Enter your request (leave blank to exit): ")
        if user_prompt.strip() == "":
            print("Exiting...")
            break
        
        # Check if input is a command (starts with /)
        if user_prompt.strip().startswith("/"):
            handle_command(user_prompt.strip())
        else:
            call_gemini(user_prompt=user_prompt)
        print()

def call_gemini(user_prompt: str, image: Image = None) -> str:
    global chat_history, GEMINI_API_KEY
    try:
        if not GEMINI_API_KEY:
            raise ValueError("GEMINI_API_KEY environment variable not set.")

        client = genai.Client()
        tools = types.Tool(function_declarations=[
            check_sbom_function,
            read_file_content_function,
            create_file_function,
            write_file_function,
            search_package_info_function,
            calculate_sha256_function])
        config = types.GenerateContentConfig(system_instruction=gemini_system_instruction,
                                                tools=[tools])

        # Add user prompt to chat history as proper Content object (not string!)
        user_content = types.Content(
            role="user",
            parts=[types.Part(text=user_prompt)]
        )
        append_to_chat_history(user_content)

        # Use chat history as contents for context continuity
        contents = chat_history.copy()
        if image:
            contents.append(image)
        
        # Quick validation: ensure all items are Content objects (prevent MALFORMED_FUNCTION_CALL)
        contents = [item if isinstance(item, types.Content) else 
                   types.Content(role="user", parts=[types.Part(text=str(item))])
                   for item in contents]

        # Retry counter for malformed function calls
        retry_count = 0
        max_retries = 3

        while True:
            response = client.models.generate_content_stream(
                model="gemini-2.5-flash",
                config=config,
                contents=contents
            )

            # Collect all chunks for function calling detection
            chunks = []
            for chunk in response:
                chunks.append(chunk)

            # Reconstruct full response from chunks
            full_response = chunks[-1] if chunks else None

            # Check if response has valid content
            if not full_response or not full_response.candidates:
                print("AI assistant: 無法取得回應，請重試。")
                break

            candidate = full_response.candidates[0]

            # Check for malformed function call or other finish reasons
            if hasattr(candidate, 'finish_reason') and candidate.finish_reason:
                finish_reason = str(candidate.finish_reason)
                if 'MALFORMED_FUNCTION_CALL' in finish_reason:
                    retry_count += 1
                    print(f"[Warning] Gemini 產生了格式錯誤的函數呼叫 (重試 {retry_count}/{max_retries})...")
                    print(f"[Debug] finish_reason: {candidate.finish_reason}")

                    if retry_count >= max_retries:
                        print("[Error] 已達到最大重試次數，請嘗試簡化您的請求或清除對話歷史。")
                        break

                    # Clear some chat history to reduce context and retry
                    if len(chat_history) > 10:
                        print(f"[Info] 清除部分對話歷史以減少上下文 (從 {len(chat_history)} 條減少到 10 條)")
                        chat_history = chat_history[-10:]
                        contents = chat_history.copy()
                    continue

            # Check if response has content and parts
            if not candidate.content or not candidate.content.parts:
                # This can happen occasionally - retry a few times then break
                retry_count += 1
                if retry_count >= max_retries:
                    print("[Error] 回應內容持續為空，請重試您的請求。")
                    break
                print(f"[Debug] Response has no content parts, retrying ({retry_count}/{max_retries})...")
                continue

            # Check if response contains function call
            if candidate.content.parts[0].function_call:
                function_call = candidate.content.parts[0].function_call
                print(f"[Tool Call] {function_call.name}: {function_call.args}")
                
                # Execute the function and get result
                function_handlers = {
                    "check_sbom": check_sbom,
                    "read_file_content": read_file_content,
                    "create_file": create_file,
                    "write_file": write_file,
                    "search_package_info": search_package_info,
                    "calculate_sha256": calculate_sha256,
                }
                
                if function_call.name in function_handlers:
                    result = function_handlers[function_call.name](**function_call.args)
                else:
                    result = "Unknown function"
                
                # Create proper Content objects for the conversation
                # 1. Model's function call (from candidate.content)
                model_function_call_content = candidate.content
                contents.append(model_function_call_content)
                append_to_chat_history(model_function_call_content)
                
                # 2. Function response using proper structure
                function_response_content = types.Content(
                    role="user",
                    parts=[types.Part.from_function_response(
                        name=function_call.name,
                        response={"result": result}
                    )]
                )
                contents.append(function_response_content)
                append_to_chat_history(function_response_content)
                
                # Continue the loop to let the model process the function result
                continue
            else:
                #print(contents[0])
                print("AI assistant: ", end="", flush=True)
                # Collect full response text for chat history
                full_response_text = ""
                # Stream output word by word with delay
                for chunk in chunks:
                    if chunk.candidates and chunk.candidates[0].content.parts:
                        for part in chunk.candidates[0].content.parts:
                            if hasattr(part, 'text') and part.text:
                                full_response_text += part.text
                                # Split text into words/tokens using regex
                                # This pattern handles Chinese characters, English words, punctuation, etc.
                                tokens = re.findall(r'[\u4e00-\u9fff]|[a-zA-Z]+|[0-9]+|[^\u4e00-\u9fffa-zA-Z0-9\s]+|\s+', part.text)

                                for token in tokens:
                                    print(token, end="", flush=True)
                                    # Add small delay for visual effect (skip delay for spaces)
                                    if token.strip():
                                        time.sleep(0.03)  # 30ms delay per token
                print()  # New line at the end
                # Save AI response to chat history as proper Content object (not string!)
                if full_response_text:
                    assistant_content = types.Content(
                        role="model",
                        parts=[types.Part(text=full_response_text)]
                    )
                    append_to_chat_history(assistant_content)
                break
    except Exception as e:
        msg = str(e)
        m = re.search(r"'message'\s*:\s*'([^']+)'", msg)
        if not m:
            m = re.search(r'"message"\s*:\s*"([^"]+)"', msg)
        if m:
            print(f"Error: {m.group(1)}")
        else:
            print(f"Error: {msg}")

if __name__ == "__main__":
    main()
