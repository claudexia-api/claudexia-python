"""Token streaming via SSE."""

from claudexia import Claudexia

client = Claudexia()

with client.messages.stream(
    model="claude-sonnet-4.6",
    max_tokens=1024,
    messages=[{"role": "user", "content": "Write a haiku about token streaming."}],
) as stream:
    for text in stream.text_stream:
        print(text, end="", flush=True)
    final = stream.get_final_message()
    print("\n\nFinal stop reason:", final.stop_reason)
