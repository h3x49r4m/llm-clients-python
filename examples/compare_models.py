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

        models_iflow = [
            ('IFLOW_ROME', ModelsIFlow.IFLOW_ROME),
            ('GLM_46', ModelsIFlow.GLM_46),
            ('KIMI_K2', ModelsIFlow.KIMI_K2),
            ('KIMI_K2_0905', ModelsIFlow.KIMI_K2_0905),
            ('QWEN3_32B', ModelsIFlow.QWEN3_32B),
            ('QWEN3_235B', ModelsIFlow.QWEN3_235B),
            ('QWEN3_235B_A22B_INSTRUCT', ModelsIFlow.QWEN3_235B_A22B_INSTRUCT),
            ('QWEN3_235B_A22B_THINKING_2507', ModelsIFlow.QWEN3_235B_A22B_THINKING_2507),
            ('QWEN3_MAX', ModelsIFlow.QWEN3_MAX),
            ('QWEN3_MAX_PREVIEW', ModelsIFlow.QWEN3_MAX_PREVIEW),
            ('QWEN3_VL_PLUS', ModelsIFlow.QWEN3_VL_PLUS),
            ('QWEN3_CODER_PLUS', ModelsIFlow.QWEN3_CODER_PLUS),
            ('DEEPSEEK_V3', ModelsIFlow.DEEPSEEK_V3),
            ('DEEPSEKK_V32', ModelsIFlow.DEEPSEKK_V32),
            ('DEEPSEEK_R1', ModelsIFlow.DEEPSEEK_R1),
        ]

        for model_name, model_enum in models_iflow:
            print(f"\n{'─' * 80}")
            print(f"Model: {model_name} ({model_enum})")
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

        models_openrouter = [
            ('DEEPSEEK_R1_0528', ModelsOpenRouter.DEEPSEEK_R1_0528),
            ('OPENAI_GPT_OSS_120B', ModelsOpenRouter.OPENAI_GPT_OSS_120B),
            ('QWEN3_CODER', ModelsOpenRouter.QWEN3_CODER),
            ('PONY_ALPHA', ModelsOpenRouter.PONY_ALPHA),
        ]

        for model_name, model_enum in models_openrouter:
            print(f"\n{'─' * 80}")
            print(f"Model: {model_name} ({model_enum})")
            print(f"{'─' * 80}")
            try:
                response = client_openrouter.respond(model_enum, messages)
                print(response)
            except Exception as e:
                print(f"ERROR: {e}")

    print("\n" + "=" * 80)
    print("COMPARISON COMPLETE")
    print("=" * 80)