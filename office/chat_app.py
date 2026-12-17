from .api import app
from .chat_api import router
app.include_router(router)

from .activity_api import router as activity_router
app.include_router(activity_router)

from .tools_api import router as tools_router
app.include_router(tools_router)

from .project_api import router as project_router
app.include_router(project_router)
