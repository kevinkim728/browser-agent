from pydantic import BaseModel, Field
from typing import Optional, Any, List


class ExtractedItem(BaseModel):
    title: Optional[str] = Field(None, description="The main name or title of the item as displayed on the page")
    price: Optional[float] = Field(None, description="The current price as a number without currency symbol (e.g., 29.99)")
    description: Optional[str] = Field(None, description="A brief summary or description of the item")
    rating: Optional[float] = Field(None, description="The rating or review score as a number (e.g., 4.5)")
    location: Optional[str] = Field(None, description="The location or address associated with the item, if present")
    availability: Optional[bool] = Field(None, description="Whether the item is available, in stock, or open")
    additional_info: Optional[str] = Field(None, description="Any other relevant details not captured by other fields, as plain text")


class ExtractedData(BaseModel):
    items: List[ExtractedItem] = Field(default=[], description="List of extracted items from the page")


class ExecutionAction(BaseModel):
    success: bool = Field(description="Whether the action was successfully completed")
    action_type: str = Field(description="Category of action: navigate, click, type, observe, or extract")
    current_url: str = Field(description="Browser URL after the action — use to verify navigation occurred")
    page_title: str = Field(description="Page title after the action — use to verify you are on the expected page")
    instruction: str = Field(description="The natural language instruction that was executed")
    execution_details: str = Field(description="What Stagehand actually did — check this when success is False")
    page_changed: bool = Field(False, description="Whether the URL changed as a result of this action")
    observe_results: Optional[List[str]] = Field(None, description="List of interactive elements found on the page — populated by observe_page")
    extract_data: Optional[Any] = Field(None, description="Structured data extracted from the page — populated by extract_page")
    action_taken: Optional[str] = Field(None, description="The specific DOM action Stagehand performed")
