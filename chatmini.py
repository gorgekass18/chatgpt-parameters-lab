from openai import OpenAI

client = OpenAI(api_key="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")

prompt = "הסבר בקצרה מהו Web Crawler ולמה הוא חשוב במנועי חיפוש"

experiments = [
    {"name": "temperature_low", "temperature": 0.2},
    {"name": "temperature_high", "temperature": 1.0},
    {"name": "tokens_low", "max_output_tokens": 40},
    {"name": "tokens_high", "max_output_tokens": 200},
    {"name": "reasoning_low", "reasoning": {"effort": "low"}},
    {"name": "reasoning_high", "reasoning": {"effort": "high"}},
]

for exp in experiments:
    params = {
        "model": "gpt-4.1-mini",
        "input": prompt,
    }

    params.update({k: v for k, v in exp.items() if k != "name"})

    response = client.responses.create(**params)

    print("\n---", exp["name"], "---")
    print(response.output_text)