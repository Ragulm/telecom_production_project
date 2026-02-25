Start-Process powershell -ArgumentList "-NoExit", "-Command", "& {cd 'D:\telecom_production_project'; .\.venv\Scripts\Activate.ps1; uvicorn api_services.crm_api:app --port 9001}"

Start-Process powershell -ArgumentList "-NoExit", "-Command", "& {cd 'D:\telecom_production_project'; .\.venv\Scripts\Activate.ps1; uvicorn api_services.order_api:app --port 9002}"

Start-Process powershell -ArgumentList "-NoExit", "-Command", "& {cd 'D:\telecom_production_project'; .\.venv\Scripts\Activate.ps1; python mcp_servers\crm_mcp_server.py}"

Start-Process powershell -ArgumentList "-NoExit", "-Command", "& {cd 'D:\telecom_production_project'; .\.venv\Scripts\Activate.ps1; python mcp_servers\order_mcp_server.py}"

Start-Process powershell -ArgumentList "-NoExit", "-Command", "& {cd 'D:\telecom_production_project'; .\.venv\Scripts\Activate.ps1; adk web --port 8000}"