import os
import platform
import subprocess
from google import genai
from google.genai import types
from pydantic import BaseModel, Field

class CommandResponse(BaseModel):
    command: str = Field(description="Safe Linux command to diagnose or solve the issue")
    explanation: str = Field(description="Brief explanation of what the command does")
    risk_level: str = Field(description="LOW, MEDIUM, or HIGH")

def check_disk_usage() -> str:
    """Checks current disk space usage on the Linux system."""
    try:
        return subprocess.check_output(["df", "-h"], text=True)[:500]
    except Exception as e:
        return f"Simulated disk output: /dev/sda1 45G used / 50G total (90% full) [Error: {e}]"

def check_memory_usage() -> str:
    """Checks current RAM and swap memory usage."""
    try:
        return subprocess.check_output(["free", "-m"], text=True)[:500]
    except Exception as e:
        return f"Simulated memory output: 7.2Gi / 8.0Gi used [Error: {e}]"

def build_system_prompt() -> str:
    os_info = f"{platform.system()} {platform.release()} ({platform.machine()})"
    cwd = os.getcwd()
    return (
        f"You are a senior Linux/DevOps SRE assistant.\n"
        f"Environment Context -> OS: {os_info} | Working Directory: {cwd}\n"
        f"Rules:\n"
        f"- Use diagnostic tools (check_disk_usage, check_memory_usage) when troubleshooting system health.\n"
        f"- NEVER suggest destructive commands like 'rm -rf /' or 'mkfs'. Flag risky commands as HIGH risk.\n"
        f"- Always respond strictly matching the JSON schema."
    )

def run_agent(user_query: str) -> CommandResponse:
    client = genai.Client()
    tool_response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=user_query,
        config=types.GenerateContentConfig(
            system_instruction=build_system_prompt(),
            tools=[check_disk_usage, check_memory_usage],
            temperature=0.1,
        ),
    )
    structured_response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=f"User Request: {user_query}\nDiagnostic Context: {tool_response.text}\nProvide the final command response.",
        config=types.GenerateContentConfig(
            system_instruction=build_system_prompt(),
            response_mime_type="application/json",
            response_schema=CommandResponse,
            temperature=0.1,
        ),
    )
    return CommandResponse.model_validate_json(structured_response.text)

if __name__ == "__main__":
    query = input("Describe your Linux/DevOps issue: ")
    result = run_agent(query)
    print(f"\n[Risk: {result.risk_level}] Recommended Command:\n  $ {result.command}\n\nWhy: {result.explanation}")
