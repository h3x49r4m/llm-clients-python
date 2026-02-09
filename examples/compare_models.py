import json
from pathlib import Path

from llm_clients.llm_client_iflow import ModelsIFlow, LLMClientIFlow
from llm_clients.llm_client_openrouter import ModelsOpenRouter, LLMClientOpenRouter

if __name__ == '__main__':

    config_path = Path(__file__).parent.parent / '.env' / 'llm_providers.json'
    with open(config_path) as f:
        config = json.load(f)

    # User query to test
    messages = [
        {'role': 'system', 'content': 'You are a helpful assistant.'},
        {'role': 'user', 'content': 'Explain quantum computing in simple terms for a beginner.'}
    ]

    print("=" * 80)
    print("QUERY COMPARISON ACROSS ALL MODELS")
    print("=" * 80)
    print(f"\nUser Query: {messages[1]['content']}\n")
    print("=" * 80)

    # Test all iFlow models
    if 'iflow' in config:
        print("\n[IFLOW MODELS]\n")
        client_iflow = LLMClientIFlow(config['iflow'])

        for model_enum in ModelsIFlow:
            print(f"\n{'─' * 80}")
            print(f"Model: {model_enum.name} ({model_enum.value})")
            print(f"{'─' * 80}")
            try:
                response = client_iflow.respond(model_enum, messages)
                print(response)
            except Exception as e:
                print(f"ERROR: {e}")

    # Test all OpenRouter models
    if 'openrouter' in config:
        print("\n\n[OPENROUTER MODELS]\n")
        client_openrouter = LLMClientOpenRouter(config['openrouter'])

        for model_enum in ModelsOpenRouter:
            print(f"\n{'─' * 80}")
            print(f"Model: {model_enum.name} ({model_enum.value})")
            print(f"{'─' * 80}")
            try:
                response = client_openrouter.respond(model_enum, messages)
                print(response)
            except Exception as e:
                print(f"ERROR: {e}")

    print("\n" + "=" * 80)
    print("COMPARISON COMPLETE")
    print("=" * 80)