LLM Clients Python
==================

A Python library for interacting with various LLM providers using a unified OpenAI-compatible interface.

Installation
------------

Using uv::

    uv sync

Using pip::

    pip install llm-clients-python

Quick Start
-----------

.. code-block:: python

    import json
    from pathlib import Path
    from llm_clients.llm_client_iflow import ModelsIFlow, LLMClientIFlow

    # Load configuration
    config_path = Path('.env/llm_providers.json')
    with open(config_path) as f:
        config = json.load(f)

    # Create client
    client = LLMClientIFlow(config['iflow'])
    client.warmup()  # Pre-establish connection for faster first request

    # Make a request with streaming
    messages = [
        {'role': 'system', 'content': 'You are a helpful assistant.'},
        {'role': 'user', 'content': 'Hello, world!'}
    ]
    response = client.respond_streaming(ModelsIFlow.GLM_46, messages)
    print(response)

Supported Providers
-------------------

iFlow
~~~~~

.. code-block:: python

    from llm_clients.llm_client_iflow import ModelsIFlow, LLMClientIFlow

    client = LLMClientIFlow(api_key='your-api-key')

Available models:

- ``IFLOW_ROME`` - iflow-rome-30ba3b
- ``GLM_46`` - glm-4.6
- ``KIMI_K2`` - kimi-k2
- ``KIMI_K2_0905`` - kimi-k2-0905
- ``QWEN3_32B`` - qwen3-32b
- ``QWEN3_235B`` - qwen3-235b
- ``QWEN3_235B_A22B_INSTRUCT`` - qwen3-235b-a22b-instruct
- ``QWEN3_235B_A22B_THINKING_2507`` - qwen3-235b-a22b-thinking-2507
- ``QWEN3_MAX`` - qwen3-max
- ``QWEN3_MAX_PREVIEW`` - qwen3-max-preview
- ``QWEN3_VL_PLUS`` - qwen3-vl-plus
- ``QWEN3_CODER_PLUS`` - qwen3-coder-plus
- ``DEEPSEEK_V3`` - deepseek-v3
- ``DEEPSEKK_V32`` - deepseek-v3.2
- ``DEEPSEEK_R1`` - deepseek-r1

OpenRouter
~~~~~~~~~~

.. code-block:: python

    from llm_clients.llm_client_openrouter import ModelsOpenRouter, LLMClientOpenRouter

    client = LLMClientOpenRouter(api_key='your-api-key')

Available models:

- ``DEEPSEEK_R1_0528`` - deepseek/deepseek-r1-0528:free
- ``OPENAI_GPT_OSS_120B`` - openai/gpt-oss-120b:free
- ``QWEN3_CODER`` - qwen/qwen3-coder:free

API Reference
-------------

LLMClientBaseOpenAI
~~~~~~~~~~~~~~~~~~~

Base class for all LLM clients.

.. code-block:: python

    client = LLMClientBaseOpenAI(api_key='your-api-key', base_url='https://api.example.com/v1')

Methods:

- ``respond(model, messages, response_format=None)`` - Get a complete response
- ``respond_streaming(model, messages, response_format=None, debug=False)`` - Get a streaming response
- ``warmup()`` - Pre-establish connection for faster first request

Performance Optimization
------------------------

The library includes several optimizations:

1. **Connection Pooling** - Reuses HTTP connections for multiple requests
2. **Time to First Token (TTFT)** - Reduced from ~5s to ~2.5s with warmup
3. **Retries** - Automatic retry on transient failures
4. **Timeouts** - Configurable timeouts to prevent hanging

Example with timing:

.. code-block:: python

    client = LLMClientIFlow(api_key='your-api-key')
    client.warmup()  # Important for fast first request

    response = client.respond_streaming(
        model=ModelsIFlow.QWEN3_32B,  # Use smaller models for faster response
        messages=messages,
        debug=True  # Shows timing breakdown
    )

Configuration
-------------

Create a ``.env/llm_providers.json`` file:

.. code-block:: json

    {
        "iflow": "your-iflow-api-key",
        "openrouter": "your-openrouter-api-key"
    }

Running Examples
----------------

.. code-block:: bash

    uv run python examples/hello_world.py

License
-------

Apache 2.0 License
