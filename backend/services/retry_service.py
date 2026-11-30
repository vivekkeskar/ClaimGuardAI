import time
from groq import RateLimitError

def invoke_with_retry(model, prompt, max_attempts=2):

    for attempt in range(max_attempts):

        start = time.perf_counter()

        try:
            result = model.invoke(prompt)

            print(
                f"LLM call completed in "
                f"{time.perf_counter() - start:.2f}s"
            )

            return result

        except RateLimitError as error:

            if attempt == max_attempts - 1:
                raise

            retry_after = error.response.headers.get(
                "retry-after"
            )

            try:
                delay = max(1, float(retry_after))
            except (TypeError, ValueError):
                delay = 5 * (2 ** attempt)

            if delay > 5:
                print(
                    f"Groq quota exceeded. "
                    f"Retry after {delay}s."
                )
                raise

            print(f"Rate limit: retrying in {delay}s")
            time.sleep(delay)
