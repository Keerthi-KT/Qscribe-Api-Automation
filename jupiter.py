import asyncio

from login_api import Login


# async def api_status():
#     """Check the API Service is running"""
#     # Login
#     res1 = await Login.login_to_app(user_name='admin_user', password='admin_pass')
#     print('Logged in:', res1, '\n')
#
#     report = await astra_controller.get_api_health()
#     if report.feedback:
#         if report.response:
#             return True
#         else:
#             return False
#     # feedback false case
#     else:
#         return False
#
# def api_status():
#     result = asyncio.run(api_status())
#     return result
