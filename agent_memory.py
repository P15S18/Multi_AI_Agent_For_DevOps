from strands import Agent
from strands.models.ollama import OllamaModel

from weather_service import get_weather
from vector_store import store_memory, search_memory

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

general_prompt = """
You are a helpful AI assistant.

Responsibilities:
- Provide concise and accurate answers.
- Use memory context only if relevant.
"""

# ============================================================
# Create Agents
# ============================================================

devops_agent = Agent(
    model=ollama_model,
    system_prompt=devops_prompt
)

general_agent = Agent(
    model=ollama_model,
    system_prompt=general_prompt
)

# ============================================================
# Short-Term Conversation Memory
# ============================================================

conversation_history = []

# ============================================================
# Interactive Chat Interface
# ============================================================

print("=" * 60)
print("🤖 Multi-Agent AI Assistant with Memory")
print("Type 'exit' or 'quit' to stop.")
print("=" * 60)

# ============================================================
# Main Chat Loop
# ============================================================

try:

    while True:

        # ====================================================
        # User Input
        # ====================================================

        user_input = input("\nAsk your query: ").strip()

        if not user_input:
            continue

        query = user_input.lower()

        # ====================================================
        # Exit Condition
        # ====================================================

        if query in ("exit", "quit"):

            print("\n👋 Goodbye!")
            break


        # ====================================================
        # Last Query Feature
        # ====================================================

        last_query_keywords = [
            "last query",
            "last question",
            "previous query",
            "previous question",
            "what did i ask",
            "my last queries",
            "last queries"
        ]

        if any(keyword in query for keyword in last_query_keywords):

            if len(conversation_history) >= 1:

                print("\n🧠 Your recent queries:\n")

                recent_queries = conversation_history[-5:]

                for i, item in enumerate(recent_queries, start=1):

                    print(f"{i}. {item['user']}")

            else:

                print("\n⚠️ No previous queries found.")

            continue

        print("\n🤖 Response:\n")

        try:

            # ====================================================
            # Retrieve Semantic Memory
            # ====================================================

            memory_context = search_memory(user_input)

            context_text = "\n".join(memory_context)

            # ====================================================
            # Build Enhanced Prompt
            # ====================================================

            enhanced_query = f"""
You are an AI assistant with long-term memory.

Relevant Previous Memory:
{context_text}

Current User Query:
{user_input}

Instructions:
- Use previous memory only if relevant.
- Answer naturally.
- Do not hallucinate.
"""

            # ====================================================
            # Routing Logic
            # ====================================================

            if any(word in query for word in [
                "weather",
                "temperature",
                "forecast",
                "rain"
            ]):

                response_text = get_weather(user_input)

            elif any(word in query for word in [
                "kubernetes",
                "docker",
                "terraform",
                "linux",
                "aws",
                "jenkins",
                "devops"
            ]):

                response = devops_agent(enhanced_query)

                response_text = (
                    response.content
                    if hasattr(response, "content")
                    else str(response)
                )

            else:

                response = general_agent(enhanced_query)

                response_text = (
                    response.content
                    if hasattr(response, "content")
                    else str(response)
                )

            # ====================================================
            # Store Conversation in Short-Term Memory
            # ====================================================

            conversation_history.append({
                "user": user_input,
                "assistant": response_text
            })

            # ====================================================
            # Store Conversation in Vector DB
            # ====================================================

            store_memory(
                f"User: {user_input}\nAssistant: {response_text}"
            )

            # ====================================================
            # Print Response
            # ====================================================

            print(response_text)

        except Exception as e:

            print(f"❌ Error while processing request: {e}")

# ============================================================
# Handle Ctrl+C Gracefully
# ============================================================

except KeyboardInterrupt:

    print("\n\n👋 Goodbye!")