import json
import time
from pathlib import Path

from llm_clients.llm_client_iflow import ModelsIFlow, LLMClientIFlow
from llm_clients.llm_client_openrouter import ModelsOpenRouter, LLMClientOpenRouter


def load_config():
    config_path = Path(__file__).parent.parent / '.env' / 'llm_providers.json'
    with open(config_path) as f:
        return json.load(f)


def test_model(client, model_enum, messages):
    print(f"\n{'─' * 80}")
    print(f"Model: {model_enum.name} ({model_enum.value})")
    print(f"{'─' * 80}")
    try:
        start = time.time()
        response = client.respond(model_enum, messages)
        elapsed = time.time() - start
        print(response)
        print(f"\n[STATS] Time: {elapsed:.2f}s | Length: {len(response)} chars")
    except Exception as e:
        print(f"ERROR: {e}")


def test_provider_models(client_class, models_enum, api_key, messages, provider_name):
    print(f"\n[{provider_name.upper()} MODELS]\n")
    client = client_class(api_key)
    for model in models_enum:
        test_model(client, model, messages)


def main():
    config = load_config()
    messages = [
        {'role': 'system', 'content': 'You are a helpful assistant.'},
        {'role': 'user', 'content': 'Explain quantum computing in simple terms for a beginner.'}
    ]

    print("=" * 80)
    print("QUERY COMPARISON ACROSS ALL MODELS")
    print("=" * 80)
    print(f"\nUser Query: {messages[1]['content']}\n")
    print("=" * 80)

    if 'iflow' in config:
        test_provider_models(LLMClientIFlow, ModelsIFlow, config['iflow'], messages, 'iflow')
    if 'openrouter' in config:
        test_provider_models(LLMClientOpenRouter, ModelsOpenRouter, config['openrouter'], messages, 'openrouter')

    print("\n" + "=" * 80)
    print("COMPARISON COMPLETE")
    print("=" * 80)


if __name__ == '__main__':
    main()