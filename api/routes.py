from fastapi import APIRouter, HTTPException, BackgroundTasks
from fastapi.responses import JSONResponse
from models.schemas import TopicRequest, WorkflowResponse, WorkflowStatus, ApprovalRequest
from workflows.linkedin_workflow import LinkedInPostWorkflow
from typing import Dict, Any, List
import uuid
import asyncio
from datetime import datetime

router = APIRouter(prefix="/api/v1", tags=["linkedin"])

# Store for workflow statuses (in production, use a proper database)
workflow_store: Dict[str, WorkflowStatus] = {}


@router.post("/create-post", response_model=WorkflowResponse)
async def create_linkedin_post(request: TopicRequest, background_tasks: BackgroundTasks):
    """Create a LinkedIn post using the CrewAI workflow"""
    try:
        workflow_id = str(uuid.uuid4())

        # Initialize workflow status
        workflow_status = WorkflowStatus(
            workflow_id=workflow_id,
            status="in_progress",
            current_step="initializing",
            progress_percentage=0.0
        )
        workflow_store[workflow_id] = workflow_status

        # Run workflow in background
        background_tasks.add_task(run_linkedin_workflow, workflow_id, request)

        return WorkflowResponse(
            status="in_progress",
            topic=request.topic,
            message=f"LinkedIn post creation started for topic: {request.topic}",
            timestamp=datetime.now()
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to start workflow: {str(e)}")


@router.get("/workflow/{workflow_id}", response_model=WorkflowStatus)
async def get_workflow_status(workflow_id: str):
    """Get the status of a running workflow"""
    if workflow_id not in workflow_store:
        raise HTTPException(status_code=404, detail="Workflow not found")

    return workflow_store[workflow_id]


@router.post("/workflow/{workflow_id}/approve", response_model=Dict[str, Any])
async def approve_workflow(workflow_id: str, approval: ApprovalRequest):
    """Approve, modify, or reject a workflow result"""
    if workflow_id not in workflow_store:
        raise HTTPException(status_code=404, detail="Workflow not found")

    workflow_status = workflow_store[workflow_id]

    if workflow_status.status != "awaiting_approval":
        raise HTTPException(status_code=400, detail="Workflow is not awaiting approval")

    # Handle approval logic
    if approval.action == "approve":
        workflow_status.status = "approved"
        return {"message": "Workflow approved successfully", "next_step": "publishing"}
    elif approval.action == "modify":
        workflow_status.status = "modification_requested"
        return {"message": "Modification requested", "feedback": approval.feedback}
    elif approval.action == "reject":
        workflow_status.status = "rejected"
        return {"message": "Workflow rejected"}
    else:
        raise HTTPException(status_code=400, detail="Invalid action")


@router.get("/workflows", response_model=List[WorkflowStatus])
async def list_workflows():
    """List all workflows"""
    return list(workflow_store.values())


@router.delete("/workflow/{workflow_id}")
async def delete_workflow(workflow_id: str):
    """Delete a workflow"""
    if workflow_id not in workflow_store:
        raise HTTPException(status_code=404, detail="Workflow not found")

    del workflow_store[workflow_id]
    return {"message": "Workflow deleted successfully"}


async def run_linkedin_workflow(workflow_id: str, request: TopicRequest):
    """Run the LinkedIn post creation workflow in background"""
    try:
        workflow = LinkedInPostWorkflow()

        # Update workflow status
        workflow_store[workflow_id].current_step = "research"
        workflow_store[workflow_id].progress_percentage = 10.0

        # Run the workflow
        result = await workflow.run_workflow(request.topic)

        # Update final status
        if result["status"] == "success":
            workflow_store[workflow_id].status = "awaiting_approval"
            workflow_store[workflow_id].current_step = "completed"
            workflow_store[workflow_id].progress_percentage = 100.0
            workflow_store[workflow_id].completed_steps = [
                "research", "compile", "seo_optimization",
                "review", "scheduling", "human_loop", "publish_preparation"
            ]
        else:
            workflow_store[workflow_id].status = "error"
            workflow_store[workflow_id].current_step = "error"

    except Exception as e:
        workflow_store[workflow_id].status = "error"
        workflow_store[workflow_id].current_step = f"error: {str(e)}"
