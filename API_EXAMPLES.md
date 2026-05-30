# API Examples

## Start API

```bash
python scripts/run_api.py
```

Open:

```text
http://127.0.0.1:8000/docs
```

## Health

PowerShell:

```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8000/health"
```

curl:

```bash
curl http://127.0.0.1:8000/health
```

## Ask

PowerShell:

```powershell
$body = @{
  question = "High DL PRB utilization, high active UE count, acceptable SINR, and low throughput. What is the likely issue?"
  top_k = 6
  backend = "local"
} | ConvertTo-Json

Invoke-RestMethod -Uri "http://127.0.0.1:8000/ask" -Method POST -Body $body -ContentType "application/json"
```

curl:

```bash
curl -X POST "http://127.0.0.1:8000/ask" \
  -H "Content-Type: application/json" \
  -d '{"question":"Why is PUCCH utilization high during busy hour?","top_k":6,"backend":"local"}'
```

## Sources

PowerShell:

```powershell
Invoke-RestMethod -Uri "http://127.0.0.1:8000/sources"
```
