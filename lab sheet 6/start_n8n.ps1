# Part E - Run n8n Locally via Docker (from Lab Sheet 6, Page 6)

Write-Host "Creating Docker volume 'n8n_data'..." -ForegroundColor Cyan
docker volume create n8n_data

Write-Host "Starting n8n Docker container on http://localhost:5678/ ..." -ForegroundColor Cyan
docker run -d `
  --name n8n `
  --restart unless-stopped `
  -p 5678:5678 `
  -e GENERIC_TIMEZONE=Asia/Colombo `
  -e TZ=Asia/Colombo `
  -e N8N_ENFORCE_SETTINGS_FILE_PERMISSIONS=true `
  -v n8n_data:/home/node/.n8n `
  docker.n8n.io/n8nio/n8n

Write-Host "`nn8n is running! Open http://localhost:5678/ in your browser." -ForegroundColor Green
Write-Host "In n8n, import 'part_e_n8n_calendar_workflow.json' or 'exercise_university_assistant_n8n_workflow.json'." -ForegroundColor Yellow
Write-Host "Configure Ollama credential Base URL as: http://host.docker.internal:11434" -ForegroundColor Yellow
