from azure.identity import DefaultAzureCredential
from openai import AzureOpenAI


credential = DefaultAzureCredential()  # Uses managed identity in Azure; falls back to dev credentials locally.

client = AzureOpenAI(
    api_version="2024-05-01-preview",
    azure_endpoint="https://demogenai001.openai.azure.com/",
    azure_ad_token=credential.get_token("https://cognitiveservices.azure.com/.default").token,
)

with open("Innovation Hub Agenda Format.docx", "rb") as f:
    message_file = client.files.create(file=f, purpose="assistants")