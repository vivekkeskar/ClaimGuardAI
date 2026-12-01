import time
from groq import RateLimitError


def invoke_with_retry(model, prompt, max_attempts=3):

    max_retry_delay = 60
    max_total_wait = 90
    total_wait = 0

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

            delay += 1

            if (
                delay > max_retry_delay
                or total_wait + delay > max_total_wait
            ):
                print(
                    f"Groq quota exceeded. "
                    f"Retry after {delay}s."
                )
                raise

            print(
                f"Rate limit: retrying in {delay}s "
                f"(attempt {attempt + 2}/{max_attempts})"
            )

            time.sleep(delay)
            total_wait += delay
