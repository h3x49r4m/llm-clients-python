from enum import Enum

from .base.llm_client_base_openai import LLMClientBaseOpenAI

class LLMClientOpenRouter(LLMClientBaseOpenAI):

    def __init__(self, api_key, base_url='https://openrouter.ai/api/v1'):
        super().__init__(api_key, base_url)


class ModelsOpenRouter(str, Enum):

    # deepseek
    DEEPSEEK_R1_0528 = 'deepseek/deepseek-r1-0528:free'

    # openai
    OPENAI_GPT_OSS_120B = 'openai/gpt-oss-120b:free'

    # QWEN
    QWEN3_CODER = 'qwen/qwen3-coder:free'

    # PONY
    PONY_ALPHA = 'openrouter/pony-alpha'
