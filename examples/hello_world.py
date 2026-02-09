import json
import time
from pathlib import Path

from llm_clients.llm_client_iflow import ModelsIFlow, LLMClientIFlow
from llm_clients.llm_client_openrouter import ModelsOpenRouter, LLMClientOpenRouter

if __name__ == '__main__':

    config_path = Path(__file__).parent.parent / '.env' / 'llm_providers.json'
    with open(config_path) as f:
        config = json.load(f)

    #client = LLMClientIFlow(config['iflow'])
    #model = ModelsIFlow.GLM_46

    client = LLMClientOpenRouter(config['openrouter'])
    model = ModelsOpenRouter.PONY_ALPHA
    #model = ModelsOpenRouter.DEEPSEEK_R1_0528

    messages = [
        {'role': 'system', 'content': 'You are a helpful assistant.'},
        {'role': 'user', 'content': 'Hello, world!'}
    ]

    print("Request 1 (before warmup):")
    start = time.time()
    print(client.respond_streaming(model, messages, debug=True))
    elapsed1 = time.time() - start
    print(f"\nTime: {elapsed1:.2f}s\n")

    print("Warming up connection...")
    client.warmup()
    print("Warmup complete.\n")

    print("Request 2 (after warmup):")
    start = time.time()
    print(client.respond_streaming(model, messages, debug=True))
    elapsed2 = time.time() - start
    print(f"\nTime: {elapsed2:.2f}s\n")

    print(f"Speed improvement: {(elapsed1 - elapsed2):.2f}s ({((elapsed1 - elapsed2) / elapsed1 * 100):.1f}%)")
