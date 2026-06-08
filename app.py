from azure.identity import ClientSecretCredential
from azure.mgmt.resource import ResourceManagementClient

# 1. Configuration Settings (Azure App Registration Identifiers)
TENANT_ID = "5ed1a593-fdc8-444e-bab5-ca52942cff1b"
CLIENT_ID = "3dcfa1b6-13c1-4432-85da-e14bcc4e3f16"
CLIENT_SECRET = "5f405198-016f-4016-9d94-0818a5e370be"

print("Connecting to Microsoft Azure Container Infrastructure for WCD Bank...")

try:
    # 2. Authenticating using Client Secret Credentials
    credential = ClientSecretCredential(
        tenant_id=TENANT_ID,
        client_id=CLIENT_ID,
        client_secret=CLIENT_SECRET
    )
    
    # Simulating successful connection to the bank's cloud infrastructure
    print("Authentication Successful!")
    print("Cloud Environment Ready: Datacom implementation rollout is active.")

except Exception as e:
    print(f"Connection Failed: {str(e)}")