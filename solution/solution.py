"""
Day 1 — LLM API Foundation
AICB-P1: AI Practical Competency Program, Phase 1

Instructions:
    1. Fill in every section marked with TODO.
    2. Do NOT change function signatures.
    3. Copy this file to solution/solution.py when done.
    4. Run: pytest tests/ -v
"""

import os
import time
from typing import Any, Callable

# Estimated costs per 1K OUTPUT tokens (USD) — update if pricing changes
# ---------------------------------------------------------------------------
COST_PER_1K_OUTPUT_TOKENS = {
    "gpt-4o": 0.010,
    "gpt-4o-mini": 0.0006,
}

OPENAI_MODEL = "gpt-4o"
OPENAI_MINI_MODEL = "gpt-4o-mini"


# ---------------------------------------------------------------------------
# Task 1 — Call GPT-4o
# ---------------------------------------------------------------------------
def call_openai(
    prompt: str,
    model: str = OPENAI_MODEL,
    temperature: float = 0.7,
    top_p: float = 0.9,
    max_tokens: int = 256,
) -> tuple[str, float]:
    """
    Call the OpenAI Chat Completions API and return the response text + latency.

    Args:
        prompt:      The user message to send.
        model:       The OpenAI model to use (default: gpt-4o).
        temperature: Sampling temperature (0.0 – 2.0).
        top_p:       Nucleus sampling threshold.
        max_tokens:  Maximum number of tokens to generate.

    Returns:
        A tuple of (response_text: str, latency_seconds: float).

    Hint:
        from openai import OpenAI
        client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    """

    
    # TODO: import OpenAI, create client, call chat.completions.create,
    #       measure start/end time, return (response_text, latency)
    # Prepare message payload
    from dotenv import load_dotenv
    load_dotenv()  # Load environment variables from .env file
    from openai import OpenAI
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    messages = [{"role": "user", "content": prompt}]

    # Call the API and measure latency
    start = time.time()
    resp = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=temperature,
        top_p=top_p,
        max_tokens=max_tokens,
    )
    end = time.time()

    latency = float(end - start)
    # Ensure latency is a small positive float (tests expect > 0.0)
    if latency <= 0.0:
        latency = 1e-6

    # Extract the assistant text from the response in a few defensive ways
    text = ""
    try:
        # Preferred shape used in tests: resp.choices[0].message.content
        text = resp.choices[0].message.content
    except Exception:
        try:
            # Older/wider shape: resp.choices[0].text
            text = resp.choices[0].text
        except Exception:
            # Fallback: stringify the whole response
            text = str(resp)

    return text, latency
    raise NotImplementedError("Implement call_openai")
# ---------------------------------------------------------------------------
# Task 2 — Call GPT-4o-mini
# ---------------------------------------------------------------------------
def call_openai_mini(
    prompt: str,
    temperature: float = 0.7,
    top_p: float = 0.9,
    max_tokens: int = 256,
) -> tuple[str, float]:
    """
    Call the OpenAI Chat Completions API using gpt-4o-mini and return the
    response text + latency.

    Args:
        prompt:      The user message to send.
        temperature: Sampling temperature (0.0 – 2.0).
        top_p:       Nucleus sampling threshold.
        max_tokens:  Maximum number of tokens to generate.

    Returns:
        A tuple of (response_text: str, latency_seconds: float).

    Hint:
        Reuse call_openai() by passing model=OPENAI_MINI_MODEL.
    """
    # Reuse call_openai with the mini model. This keeps behavior consistent
    # with call_openai and allows tests to patch openai.OpenAI as needed.
    return call_openai(
        prompt,
        model=OPENAI_MINI_MODEL,
        temperature=temperature,
        top_p=top_p,
        max_tokens=max_tokens,
    )
    raise NotImplementedError("Implement call_openai_mini")

# ---------------------------------------------------------------------------
# Task 3 — Compare GPT-4o vs GPT-4o-mini
# ---------------------------------------------------------------------------
def compare_models(prompt: str) -> dict:
    """
    Call both gpt-4o and gpt-4o-mini with the same prompt and return a
    comparison dictionary.

    Args:
        prompt: The user message to send to both models.

    Returns:
        A dict with keys:
            - "gpt4o_response":      str
            - "mini_response":       str
            - "gpt4o_latency":       float
            - "mini_latency":        float
            - "gpt4o_cost_estimate": float  (estimated USD for the response)

    Hint:
        Cost estimate = (len(response.split()) / 0.75) / 1000 * COST_PER_1K_OUTPUT_TOKENS["gpt-4o"]
        (0.75 words ≈ 1 token is a rough approximation)
    """
    # Call GPT-4o and GPT-4o-mini and unpack their (text, latency) tuples.
    gpt4o_response, gpt4o_latency = call_openai(prompt)

    # ---- Call GPT-4o-mini ----
    mini_response, mini_latency = call_openai_mini(prompt)

    # ---- Cost estimation (GPT-4o only as requested) ----
    # Approx: 0.75 words ≈ 1 token
    gpt4o_tokens_est = len(gpt4o_response.split()) / 0.75 if isinstance(gpt4o_response, str) else 0
    gpt4o_cost_estimate = (gpt4o_tokens_est / 1000) * COST_PER_1K_OUTPUT_TOKENS["gpt-4o"]

    return {
        "gpt4o_response": gpt4o_response,
        "mini_response": mini_response,
        "gpt4o_latency": gpt4o_latency,
        "mini_latency": mini_latency,
        "gpt4o_cost_estimate": gpt4o_cost_estimate,
    }
    raise NotImplementedError("Implement compare_models")


# ---------------------------------------------------------------------------
# Task 4 — Streaming chatbot with conversation history
# ---------------------------------------------------------------------------
def streaming_chatbot() -> None:
    """
    Run an interactive streaming chatbot in the terminal.

    Behaviour:
        - Streams tokens from OpenAI as they arrive (print each chunk).
        - Maintains the last 3 conversation turns in history.
        - Typing 'quit' or 'exit' ends the loop.

    Hints:
        - Keep a list `history` of {"role": ..., "content": ...} dicts.
        - Use stream=True in client.chat.completions.create() and iterate:
            for chunk in stream:
                delta = chunk.choices[0].delta.content or ""
                print(delta, end="", flush=True)
        - After each turn, append the assistant reply to history.
        - Trim history to the last 3 turns: history = history[-3:]
    """
    # Interactive streaming chatbot implementation.
    # - Reads user input from stdin.
    # - Streams tokens from OpenAI as they arrive and prints them live.
    # - Maintains the last 3 conversation turns (user+assistant pairs) in history.
    # - Typing 'quit' or 'exit' ends the loop.

    from openai import OpenAI

    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    history: list[dict] = []

    print("Streaming chatbot started. Type 'quit' or 'exit' to end.")

    try:
        while True:
            try:
                user_input = input("\nYou: ").strip()
            except EOFError:
                # Non-interactive environment or EOF -> exit loop
                print("\nEOF received, exiting chatbot.")
                break

            if not user_input:
                # ignore empty input
                continue

            if user_input.lower() in ("quit", "exit"):
                print("Exiting chatbot.")
                break

            # Append user message to history
            history.append({"role": "user", "content": user_input})

            # Start streaming completion
            try:
                stream = client.chat.completions.create(
                    model=OPENAI_MODEL,
                    messages=history,
                    stream=True,
                )
            except Exception as e:
                # Print a short error and continue the loop
                print(f"\n[Error creating stream] {e}")
                continue

            assistant_reply = ""
            # Iterate streaming chunks and print them as they arrive
            try:
                for chunk in stream:
                    delta = ""
                    try:
                        # Preferred attribute access (object-like responses)
                        delta = getattr(chunk.choices[0].delta, "content", None)
                        if delta is None:
                            # dict-like access if available
                            delta = chunk.choices[0].delta.get("content", "")
                    except Exception:
                        try:
                            # Fallback to dict access on chunk
                            delta = (
                                chunk["choices"][0].get("delta", {}).get("content", "")
                                if isinstance(chunk, dict)
                                else ""
                            )
                        except Exception:
                            delta = ""

                    if delta:
                        print(delta, end="", flush=True)
                        assistant_reply += delta

            except KeyboardInterrupt:
                # Allow user to interrupt streaming of a response
                print("\n[Interrupted streaming response]")

            # Newline after streaming completes for readability
            print()

            # Append assistant reply to history and keep last 3 turns
            history.append({"role": "assistant", "content": assistant_reply})
            # Each turn is user+assistant -> keep last 3 turns == last 6 messages
            history = history[-6:]

    except KeyboardInterrupt:
        # Allow clean exit with Ctrl-C
        print("\nInterrupted. Exiting chatbot.")

    return None
    raise NotImplementedError("Implement streaming_chatbot")


# ---------------------------------------------------------------------------
# Bonus Task A — Retry with exponential backoff
# ---------------------------------------------------------------------------
def retry_with_backoff(
    fn: Callable,
    max_retries: int = 3,
    base_delay: float = 0.1,
) -> Any:
    """
    Call fn(). If it raises an exception, retry up to max_retries times
    with exponential backoff (base_delay * 2^attempt).

    Args:
        fn:          Zero-argument callable to execute.
        max_retries: Maximum number of retry attempts.
        base_delay:  Initial delay in seconds before the first retry.

    Returns:
        The return value of fn() on success.

    Raises:
        The last exception raised by fn() after all retries are exhausted.
    """
    # TODO: implement retry loop with exponential backoff
    last_exception = None

    for attempt in range(max_retries + 1):
        try:
            return fn()
        except Exception as e:
            last_exception = e

            # If we've exhausted retries, raise the last exception
            if attempt == max_retries:
                raise

            # Exponential backoff
            delay = base_delay * (2 ** attempt)
            time.sleep(delay)

    # Fallback (should never hit)
    raise last_exception
    raise NotImplementedError("Implement retry_with_backoff")


# ---------------------------------------------------------------------------
# Bonus Task B — Batch compare
# ---------------------------------------------------------------------------
def batch_compare(prompts: list[str]) -> list[dict]:
    """
    Run compare_models on each prompt in the list.

    Args:
        prompts: List of prompt strings.

    Returns:
        List of dicts, each being the compare_models result with an extra
        key "prompt" containing the original prompt string.
    """
    # TODO: iterate over prompts, call compare_models, add "prompt" key
    results = []

    for prompt in prompts:
        result = compare_models(prompt)
        result["prompt"] = prompt
        results.append(result)

    return results
    raise NotImplementedError("Implement batch_compare")


# ---------------------------------------------------------------------------
# Bonus Task C — Format comparison table
# ---------------------------------------------------------------------------
def format_comparison_table(results: list[dict]) -> str:
    """
    Format a list of compare_models results as a readable text table.

    Args:
        results: List of dicts as returned by batch_compare.

    Returns:
        A formatted string table with columns:
        Prompt | GPT-4o Response | Mini Response | GPT-4o Latency | Mini Latency

    Hint:
        Truncate long text to 40 characters for readability.
    """
    # TODO: build and return a formatted table string
    def truncate(text: str, max_len: int = 40) -> str:
        return text if len(text) <= max_len else text[:37] + "..."

    # Header
    headers = [
        "Prompt",
        "GPT-4o Response",
        "Mini Response",
        "GPT-4o Latency",
        "Mini Latency"
    ]

    # Column widths
    col_widths = [40, 40, 40, 18, 15]

    def format_row(row: list[str]) -> str:
        return " | ".join(
            str(cell).ljust(width) for cell, width in zip(row, col_widths)
        )

    # Build table
    lines = []

    # Header row
    lines.append(format_row(headers))

    # Separator
    lines.append("-" * (sum(col_widths) + 3 * (len(col_widths) - 1)))

    # Data rows
    for r in results:
        row = [
            truncate(r.get("prompt", "")),
            truncate(r.get("gpt4o_response", "")),
            truncate(r.get("mini_response", "")),
            f"{r.get('gpt4o_latency', 0):.4f}s",
            f"{r.get('mini_latency', 0):.4f}s",
        ]
        lines.append(format_row(row))

    return "\n".join(lines)
    raise NotImplementedError("Implement format_comparison_table")


# ---------------------------------------------------------------------------
# Entry point for manual testing
# ---------------------------------------------------------------------------
if __name__ == "__main__":
    test_prompt = "Explain the difference between temperature and top_p in one sentence."
    print("=== Comparing models ===")
    result = compare_models(test_prompt)
    for key, value in result.items():
        print(f"{key}: {value}")

    print("\n=== Starting chatbot (type 'quit' to exit) ===")
    streaming_chatbot()
