import json
from pathlib import Path

from llm_clients.llm_client_iflow import ModelsIFlow, LLMClientIFlow

if __name__ == '__main__':

    config_path = Path(__file__).parent.parent / '.env' / 'llm_providers.json'
    with open(config_path) as f:
        config = json.load(f)

    client = LLMClientIFlow(config['iflow'])
    model = ModelsIFlow.GLM_46

    messages = [
        {'role': 'system', 'content': 'You are a helpful assistant.'},
        {'role': 'user', 'content': 'Hello, world!'}
    ]
    print(client.respond(model, messages))
