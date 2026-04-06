# Plant_AI
🌿 Plant AI: Multi-Agent Garden Assistant
📖 Overview
Plant AI is a multi-agent system designed to help users manage gardening tasks and research plant care. Built using the Google Agent Development Kit (ADK) , the system coordinates specialized agents to interact with data sources and external knowledge like Wikipedia.
________________________________________
🏗️ Architecture
The system utilizes a primary coordinator and specialized sub-agents to handle complex workflows:
•	👑 Plant AI (Root Agent): The main entry point for the application. It greets the user, saves their prompt to the system state, and delegates control to the workflow .
•	🔍 Research Agent: A domain expert that uses the Wikipedia tool to gather information on plant care, sunlight requirements, and soil conditions .
•	🛠️ Task Agent: A system manager that interacts with structured data to store and retrieve gardening chores . Also, it marks a task as completed and remove it from the pending list 
________________________________________
✨ Core Features
•	🗄️ Structured Data Storage: Maintains a persistent record of garden tasks and plant locations.
•	🌐 External Knowledge Integration: Leverages Langchain tools to perform real-time research via Wikipedia .
•	🔄 Multi-Step Workflows: Uses a SequentialAgent to gather data and format a friendly response for the user .
________________________________________
🛠️ Prerequisites
🔑 Required APIs
The following Google Cloud services must be enabled:
•	Cloud Run API (run.googleapis.com) 
•	Artifact Registry API (artifactregistry.googleapis.com) 
•	Cloud Build API (cloudbuild.googleapis.com) 
•	Vertex AI API (aiplatform.googleapis.com) 
•	Compute Engine API (compute.googleapis.com) 
📦 Dependencies
The project uses the following lightweight Python libraries:
•	google-adk==1.14.0 
•	langchain-community==0.3.27 
•	wikipedia==1.4.0 
•	python-dotenv 
________________________________________
🚀 Installation and Setup
1.	Clone the Repository: Ensure your agent.py and __init__.py are in the root directory.
2.	Configure Environment: Set up a .env file to load your model configuration.
3.	Service Account Permissions: Ensure the service account has the necessary IAM roles for Cloud Run deployment.
________________________________________
☁️ Deployment
Deploy the system to Google Cloud Run using the ADK deployment command:
uvx --from google-adk==1.14.0 \
  adk deploy cloud_run \
  --project=$PROJECT_ID \
  --region=europe-west1 \
  --service_name=plant-ai \
  --with_ui \
  . \
  -- \
  --service-account=$SERVICE_ACCOUNT
________________________________________
📸Snapshots
<img width="1866" height="736" alt="image" src="https://github.com/user-attachments/assets/40fa1deb-71e9-4d32-af35-f4e63b266ab9" />

<img width="1869" height="760" alt="image" src="https://github.com/user-attachments/assets/6a404853-b07d-455f-b134-dee668307ffd" />

<img width="1921" height="783" alt="Screenshot 2026-04-06 220518" src="https://github.com/user-attachments/assets/ab61bbfe-86aa-4d2a-b8b2-da13d4596c67" />

<img width="1923" height="752" alt="image" src="https://github.com/user-attachments/assets/87e9631a-e106-4eb7-a3a3-4708ceb00127" />

________________________________________

