import os
import sys
from pathlib import Path

from azure.core.exceptions import ResourceExistsError
from azure.identity import DefaultAzureCredential
from azure.storage.blob import BlobServiceClient
from dotenv import load_dotenv

load_dotenv()

MODES = {
    "employees": {
        "container_env": "AZURE_STORAGE_CONTAINER_EMPLOYEES",
        "path": Path("data/employees.json"),
        "blob": "employees/employees.json",
    },
    "tasks": {
        "container_env": "AZURE_STORAGE_CONTAINER_TASKS",
        "path": Path("data/tasks.json"),
        "blob": "tasks/tasks.json",
    },
}

ALIASES = {"e": "employees", "employee": "employees", "t": "tasks", "task": "tasks"}

mode = sys.argv[1].strip().lower()
mode = ALIASES.get(mode, mode)
if mode not in MODES:
    sys.exit(f"Unknown mode: {sys.argv[1]} (expected one of: {', '.join(MODES)})")

cfg = MODES[mode]
container_name = os.environ[cfg["container_env"]]

service = BlobServiceClient(
    account_url=os.environ["AZURE_STORAGE_ACCOUNT_URL"],
    credential=DefaultAzureCredential(),
)
container = service.get_container_client(container_name)

try:
    container.create_container()
    print(f"Created container: {container_name}")
except ResourceExistsError:
    print(f"Container already exists: {container_name}")

with cfg["path"].open("rb") as file:
    container.upload_blob(cfg["blob"], file, overwrite=True)

print(f"Successfully uploaded {cfg['path'].name}")
print(f"Azure blob name: {cfg['blob']}")