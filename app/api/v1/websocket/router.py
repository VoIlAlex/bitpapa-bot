from fastapi import APIRouter

from api.v1.websocket import views

router = APIRouter()
router.add_api_websocket_route(
    "/offers/{offer_id}/websocket/",
    endpoint=views.websocket_endpoint
)
router.add_api_websocket_route(
    "/websocket/ping/",
    endpoint=views.websocket_ping
)

