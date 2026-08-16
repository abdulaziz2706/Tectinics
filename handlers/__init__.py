from aiogram import Router
from .start import router as start_router
from .admin import router as admin_router
from .menu import router as menu_router
from .product import router as product_router

main_router = Router()

main_router.include_router(start_router)
main_router.include_router(admin_router)
main_router.include_router(menu_router)
main_router.include_router(product_router)