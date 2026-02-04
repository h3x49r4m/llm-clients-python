from enum import Enum

from .base.llm_client_base_openai import LLMClientBaseOpenAI

class LLMClientIFlow(LLMClientBaseOpenAI):

    def __init__(self, api_key, base_url='https://apis.iflow.cn/v1'):
        super().__init__(api_key, base_url)


class ModelsIFlow(str, Enum):
    """
    Ref: https://platform.iflow.cn/models
    """    

    # iflow
    IFLOW_ROME = 'iflow-rome-30ba3b'

    # glm
    GLM_46 = 'glm-4.6'

    # kimi
    KIMI_K2 = 'kimi-k2'
    KIMI_K2_0905 = 'kimi-k2-0905'

    # qwen
    QWEN3_32B = 'qwen3-32b'
    QWEN3_235B = 'qwen3-235b'
    QWEN3_235B_A22B_INSTRUCT = 'qwen3-235b-a22b-instruct'
    QWEN3_235B_A22B_THINKING_2507 = 'qwen3-235b-a22b-thinking-2507'
    QWEN3_MAX = 'qwen3-max'
    QWEN3_MAX_PREVIEW = 'qwen3-max-preview'
    QWEN3_VL_PLUS = 'qwen3-vl-plus'
    QWEN3_CODER_PLUS = 'qwen3-coder-plus'

    # deepseek
    DEEPSEEK_V3 = 'deepseek-v3'
    DEEPSEKK_V32 = 'deepseek-v3.2'
    DEEPSEEK_R1 = 'deepseek-r1'
