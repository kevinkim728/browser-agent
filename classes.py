from pydantic import BaseModel, Field
from typing import Optional, Any


class ExecutionAction(BaseModel):
    success: bool = Field(description="Whether the action was successfully completed")
    action_type: str = Field(description="Category of action: navigate, click, type, observe, or extract")
    current_url: str = Field(description="Browser URL after the action — use to verify navigation occurred")
    page_title: str = Field(description="Page title after the action — use to verify you are on the expected page")
    instruction: str = Field(description="The natural language instruction that was executed")
    execution_details: str = Field(description="What Stagehand actually did — check this when success is False")
    page_changed: bool = Field(False, description="Whether the URL changed as a result of this action")
    result_data: Optional[Any] = Field(None, description="Returned data — populated by observe and extract actions")
    action_taken: Optional[str] = Field(None, description="The specific DOM action Stagehand performed")
