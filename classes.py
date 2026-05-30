from pydantic import BaseModel, Field
from typing import Optional, Any, List, Annotated


class ExtractedItem(BaseModel):
    title: Optional[str] = Field(None, description="The main name or title of the item as displayed on the page")
    price: Optional[float] = Field(None, description="The current price as a number without currency symbol (e.g., 29.99)")
    description: Optional[str] = Field(None, description="Any brief descriptive text shown with the result such as condition, sale status, category, or type (e.g. 'Pre-owned', 'SALE', 'Sushi restaurant', 'Refurbished')")
    rating: Optional[float] = Field(None, description="The rating or review score as a number (e.g., 4.5)")
    location: Optional[str] = Field(None, description="The location or address associated with the item, if present")
    availability: Optional[bool] = Field(None, description="Whether the item is available, in stock, or open")
    url: Optional[Annotated[str, Field(json_schema_extra={"format": "uri"})]] = Field(None, description="The full absolute URL starting with https:// to the item's page")
    additional_info: Optional[str] = Field(None, description="Any other relevant details not captured by other fields, as plain text")


class ExtractedData(BaseModel):
    items: List[ExtractedItem] = []


class ExecutionAction(BaseModel):
    success: bool
    action_type: str
    current_url: str
    page_title: str
    instruction: str
    execution_details: str
    page_changed: bool = False
    observe_results: Optional[List[str]] = None
    extract_data: Optional[Any] = None
    action_taken: Optional[str] = None
