from strands import Agent
from strands.models.ollama import OllamaModel
#from strands_tools import http_request
from weather_service import get_weather

# ============================================================
# Configure Local Ollama Model
# ============================================================
ollama_model = OllamaModel(
    host="http://localhost:11434",
    model_id="llama3.2"
)

# ============================================================
# System Prompts
# ============================================================

devops_prompt = """
You are an expert DevOps and Cloud assistant.

Responsibilities:
- Answer Kubernetes, Docker, Linux, AWS, Terraform, CI/CD questions.
- Provide detailed and structured responses.
- Use bullet points.
- Explain commands with examples.
"""

weather_prompt = """
You are a weather assistant.

Responsibilities:
- Provide weather and forecast information.
- Use HTTP tools when needed.
"""

general_prompt = """
You are a helpful AI assistant.
Provide clear and concise answers.
"""

# ============================================================
# Create Agents
# ============================================================

# DevOps Agent (NO tools)
devops_agent = Agent(
    model=ollama_model,
    system_prompt=devops_prompt
)

# Weather Agent (WITH HTTP tool)
# weather_agent = Agent(
#     model=ollama_model,
#     system_prompt=weather_prompt,
#     tools=[http_request]
# )

# General Agent
general_agent = Agent(
    model=ollama_model,
    system_prompt=general_prompt
)

# ============================================================
# Interactive Chat Interface
# ============================================================

print("=" * 60)
print("🤖 Multi-Agent AI Assistant")
print("Type 'exit' or 'quit' to stop.")
print("=" * 60)

# ============================================================
# Main Chat Loop
# ============================================================

try:
    while True:

        user_input = input("\nAsk your query: ").strip()

        # Skip blank input
        if not user_input:
            continue

        # Exit
        if user_input.lower() in ("exit", "quit"):
            print("\n👋 Goodbye!")
            break

        print("\n🤖 Response:\n")

        try:

            query = user_input.lower()

            # ====================================================
            # Routing Logic
            # ====================================================

            if any(word in query for word in [
                "weather", "temperature", "forecast", "rain"
            ]):
                response = get_weather(user_input)

            elif any(word in query for word in [
                "kubernetes", "docker", "terraform",
                "linux", "aws", "jenkins", "devops"
            ]):
                response = devops_agent(user_input)

            else:
                response = general_agent(user_input)

            # ====================================================
            # Print Response
            # ====================================================

            if hasattr(response, "content"):
                print(response.content)
            else:
                print(response)

        except Exception as e:
            print(f"❌ Error while processing request: {e}")

except KeyboardInterrupt:
    print("\n\n👋 Goodbye!")