# Groq API Setup Guide

## Overview
This system uses Groq's free-tier API with the `gemma2-9b-it` model for AI-powered complaint risk assessment. Groq provides extremely fast inference with open-source models.

## Why Groq?
- **Free tier**: 30 requests per minute for development
- **Fast inference**: Sub-second response times
- **Reliable**: Production-grade infrastructure
- **Open models**: gemma2-9b-it for transparency
- **No credit card needed**: For free tier

## Step-by-Step Setup

### 1. Create Groq Account
Visit: https://console.groq.com/

Click "Sign Up" and create an account:
- Email address
- Password
- Accept terms

### 2. Generate API Key
1. Log in to Groq Console
2. Navigate to "API Keys" section
3. Click "Create New Key"
4. Copy the generated API key (save it securely)
5. **Never commit this key to version control**

### 3. Configure Environment Variable

Create or update `.env` file in the `backend/` directory:

```bash
GROQ_API_KEY=gsk_your_actual_key_here
```

### 4. Verify Installation

Run the verification script:

```bash
cd backend
python -c "
from agents.risk_assessment_agent import llm
response = llm.invoke('Hello, test if you work!')
print('✓ Groq API is working correctly')
print(f'Response: {response.content[:100]}...')
"
```

Expected output:
```
✓ Groq API is working correctly
Response: Hello! I'm working perfectly...
```

## API Models Available

The system is configured to use `gemma2-9b-it`, but you can use other models:

### Recommended Models
- **gemma2-9b-it** (Default)
  - 9B parameters
  - Instruction-tuned
  - Best balance of speed and quality
  - ~0.5-1s latency

- **llama-3.3-70b-versatile**
  - 70B parameters
  - More capable for complex reasoning
  - Slower but more accurate
  - ~2-3s latency

- **mixtral-8x7b-32768**
  - Mixture of Experts model
  - Good for specialized tasks
  - ~1-2s latency

### Switching Models
Update in `backend/agents/risk_assessment_agent.py`:

```python
llm = ChatGroq(
    model="llama-3.3-70b-versatile",  # Change this
    api_key=GROQ_API_KEY,
    temperature=0.7,
    max_tokens=1024
)
```

## Rate Limits

### Free Tier
- 30 requests per minute
- 100 requests per day
- Max tokens per request: varies by model

### Upgrading to Paid
Visit API dashboard → Billing → Upgrade Plan

For production:
- Pay-as-you-go pricing (~$0.0001 per 1K tokens)
- No rate limiting for paid tier
- Volume discounts available

## Troubleshooting

### Issue: "GROQ_API_KEY not set"
```
Solution:
1. Check .env file exists in backend/ directory
2. Verify key format: should start with 'gsk_'
3. Reload environment: restart FastAPI server
4. Check no extra spaces: GROQ_API_KEY=gsk_xxxxx (no spaces)
```

### Issue: "401 Authentication Error"
```
Solution:
1. Generate new API key (old one might be revoked)
2. Update .env file
3. Restart application
4. Verify key is correct (copy from console, don't type)
```

### Issue: "429 Rate Limit Exceeded"
```
Solution:
1. For development: Wait 60 seconds, retry
2. Implement retry logic with exponential backoff
3. Batch requests efficiently
4. Upgrade to paid tier for production
```

### Issue: "503 Service Unavailable"
```
Solution:
1. Groq infrastructure might be temporarily down
2. Retry after 30 seconds
3. Check status at https://status.groq.com/
4. Report issue if persists
```

## Integration Details

### How Risk Assessment Uses Groq

1. **Request Flow**:
   ```
   Complaint Data
        ↓
   Extract Features (Local)
        ↓
   Build Prompt with Context
        ↓
   Send to Groq API
        ↓
   Parse Response
        ↓
   Store Assessment in Database
   ```

2. **Prompt Engineering**:
   - System extracts safety indicators locally (fast)
   - Sends structured prompt to Groq
   - Groq performs semantic analysis
   - Returns structured JSON response
   - Response is validated and stored

3. **Response Format**:
   ```json
   {
     "risk_level": "High",
     "risk_score": 0.75,
     "reasoning": "Multiple safety concerns...",
     "key_concerns": ["Patient safety", "Batch contamination"],
     "recommendations": ["Immediate recall", "Root cause analysis"]
   }
   ```

## Monitoring and Analytics

### Track API Usage
In Groq Console → Usage Dashboard:
- View requests per day
- Monitor tokens used
- Track response times
- Check error rates

### Optimize Costs
- Cache frequent requests
- Batch similar complaints
- Use shorter prompts
- Monitor response quality

## Security Best Practices

1. **Never share your API key**
   - Don't commit to Git
   - Don't hardcode in code
   - Use environment variables only

2. **Rotate keys regularly**
   - Generate new key monthly
   - Revoke old key immediately
   - Update all environments

3. **Monitor usage**
   - Set up email alerts for usage spikes
   - Check daily usage patterns
   - Investigate anomalies

4. **Use in secure environments**
   - Only send complaint text (no PII beyond customer name)
   - Don't send proprietary formulas
   - Remove sensitive information if needed

## Production Deployment

1. **Use environment-specific API keys**
   ```
   GROQ_API_KEY_DEV=gsk_...
   GROQ_API_KEY_PROD=gsk_...
   ```

2. **Implement request caching**
   - Cache assessments for identical complaints
   - Reduces API calls by 30-40%
   - Saves on tokens

3. **Add circuit breaker**
   - Fallback to basic assessment if Groq is down
   - Don't fail user requests
   - Continue with degraded functionality

4. **Monitor SLA**
   - Track response times
   - Alert if latency > 5s
   - Fall back if failures > 5%

5. **Cost management**
   - Set monthly budget alerts
   - Estimate costs: (requests/month) × (avg tokens) × (price per token)
   - Example: 10k requests × 500 tokens × $0.0001 = $500/month

## Support and Resources

- **Groq Documentation**: https://console.groq.com/docs
- **API Reference**: https://console.groq.com/docs/api-reference
- **Status Page**: https://status.groq.com/
- **Community**: Discord at https://discord.gg/groq

## Additional AI Features Using Groq

The system can easily extend to use Groq for:
- **Completeness Checking**: Use llama-3.3-70b for detailed analysis
- **Duplicate Detection**: Use embedding models for similarity
- **Root Cause Analysis**: Use 70B model for reasoning
- **CAPA Recommendations**: Structured outputs with JSON schema
- **Complaint Summarization**: Vision capabilities for PDFs
