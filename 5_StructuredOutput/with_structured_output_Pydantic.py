from dotenv import load_dotenv
from typing import Literal, Optional

from langchain_google_genai import ChatGoogleGenerativeAI
from pydantic import BaseModel, Field

load_dotenv()


class Review(BaseModel):
    key_themes: list[str] = Field(
        description="List all key themes discussed in the review."
    )
    summary: str = Field(
        description="Provide a brief summary of the review."
    )
    sentiment: Literal["positive", "negative", "neutral"] = Field(
        description="Classify the sentiment as positive, negative, or neutral."
    )
    pros: Optional[list[str]] = Field(
        default=None,
        description="List the advantages mentioned in the review."
    )
    cons: Optional[list[str]] = Field(
        default=None,
        description="List the disadvantages mentioned in the review."
    )


model = ChatGoogleGenerativeAI(
    model="gemini-3.1-flash-lite-preview"
)

structured_model = model.with_structured_output(Review)

result = structured_model.invoke(
    """
    I recently upgraded to the Samsung Galaxy S24 Ultra, and I must say,
    it's an absolute powerhouse! The Snapdragon 8 Gen 3 processor makes
    everything lightning fast-whether I'm gaming, multitasking, or editing
    photos. The 5000mAh battery easily lasts a full day even with heavy use,
    and the 45W fast charging is a lifesaver.

    The S-Pen integration is a great touch for note-taking and quick sketches,
    though I don't use it often. What really blew me away is the 200MP
    camera-the night mode is stunning, capturing crisp, vibrant images even
    in low light. Zooming up to 100x works well for distant objects, but
    anything beyond 30x loses quality.

    However, the weight and size make it uncomfortable for one-handed use.
    Samsung's One UI still comes with bloatware, and the $1,300 price tag is
    difficult to justify.

    Pros:
    - Powerful processor
    - Stunning 200MP camera
    - Long battery life and fast charging
    - S-Pen support

    Cons:
    - Bulky and heavy
    - One UI bloatware
    - Expensive
    """
)

print(result)
print(result.model_dump())
