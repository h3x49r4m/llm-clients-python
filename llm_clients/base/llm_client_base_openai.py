from openai import OpenAI


class LLMClientBaseOpenAI:

    def __init__(self, api_key, base_url):
        self.client = OpenAI(base_url=base_url, api_key=api_key)


    def respond(self, model, messages, response_format=None):
        try:
            if response_format:
                response = self.client.chat.completions.create(
                    model=model,
                    messages=messages,
                    response_format=response_format
                )
            else:
                response = self.client.chat.completions.create(
                    model=model,
                    messages=messages
                )
            return response.choices[0].message.content.strip()

        except Exception as e:
            print(f"ERROR: LLM responded failed (msg: {e}).")
            return ''


    def respond_streaming(self, model, messages, response_format=None):
        try:
            results = ''
            response = self.client.chat.completions.create(
                model=model,
                messages=messages,
                stream=True
            )

            for chunk in response:
                if chunk.choices[0].delta.content is not None:
                    content = chunk.choices[0].delta.content
                    print(content, end="", flush=True)
                    results += content
            return results

        except Exception as e:
            print(f"ERROR: LLM responded failed (msg: {e}).")
            exit(-1)
