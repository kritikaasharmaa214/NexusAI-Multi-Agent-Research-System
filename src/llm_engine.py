import time
import logging

from google import genai
from google.genai import types

from src.config import settings


logger = logging.getLogger(__name__)


class LLMEngine:

    def __init__(self):

        settings.validate()

        self.client = genai.Client(
            api_key=settings.api_key
        )

        self.model = settings.model

    def generate_with_retry(self, prompt, config):

        for attempt in range(settings.max_retries):

            try:

                return self.client.models.generate_content(
                    model=self.model,
                    contents=prompt,
                    config=config
                )

            except Exception as error:

                code = getattr(error, "code", None)

                retryable = code in (
                    500, 502, 503, 504
                )

                last_attempt = (
                    attempt == settings.max_retries - 1
                )

                if not retryable or last_attempt:
                    raise

                delay = 5 * (2 ** attempt)

                logger.warning(
                    "API unavailable. Retrying in %s seconds.",
                    delay
                )

                time.sleep(delay)

    def generate(
        self,
        prompt,
        system_instruction="You are an expert AI assistant."
    ):

        response = self.generate_with_retry(
            prompt,
            types.GenerateContentConfig(
                system_instruction=system_instruction,
                temperature=0.2
            )
        )

        if not response.text:
            raise RuntimeError("Empty LLM response.")

        return response.text

    def generate_structured(self, prompt, schema):

        response = self.generate_with_retry(
            prompt,
            types.GenerateContentConfig(
                temperature=0.1,
                response_mime_type="application/json",
                response_schema=schema
            )
        )

        if not response.text:
            raise RuntimeError("Empty structured response.")

        return schema.model_validate_json(
            response.text
        )
