# AI Communication Assistant - Setup Guide

## Quick Start

### 1. Prerequisites
- Python 3.8 or higher
- Node.js 18 or higher
- Gmail account with App Password
- OpenAI API key

### 2. Installation

#### Option A: Automated Setup (Recommended)
```bash
# Clone or download the project
# Navigate to the project directory
python start.py
```

#### Option B: Manual Setup

**Backend Setup:**
```bash
# Install Python dependencies
pip install -r requirements.txt

# Configure environment
cp env.example .env
# Edit .env with your credentials

# Start backend
cd backend
python main.py
```

**Frontend Setup:**
```bash
# Install Node.js dependencies
cd frontend
npm install

# Start frontend
npm run dev
```

### 3. Configuration

Edit the `.env` file with your credentials:

```env
# Email Configuration
EMAIL_ADDRESS=your-email@gmail.com
EMAIL_PASSWORD=your-app-password

# OpenAI Configuration  
OPENAI_API_KEY=your-openai-api-key

# Database (optional)
DATABASE_URL=sqlite:///./ai_assistant.db
```

### 4. Gmail Setup

1. **Enable 2-Factor Authentication**
   - Go to your Google Account settings
   - Security → 2-Step Verification
   - Enable 2FA if not already enabled

2. **Generate App Password**
   - Go to Security → 2-Step Verification → App passwords
   - Select "Mail" as the app
   - Copy the generated password
   - Use this password in `EMAIL_PASSWORD`

### 5. OpenAI Setup

1. **Get API Key**
   - Visit [OpenAI Platform](https://platform.openai.com/api-keys)
   - Create a new API key
   - Copy the key to `OPENAI_API_KEY`

2. **Add Credits**
   - Add credits to your OpenAI account
   - The app uses GPT-3.5-turbo (cost-effective)

### 6. Running the Application

1. **Start Backend:**
   ```bash
   python run_backend.py
   ```
   - Backend runs on http://localhost:8000
   - API docs at http://localhost:8000/docs

2. **Start Frontend:**
   ```bash
   python start_frontend.py
   ```
   - Frontend runs on http://localhost:3000

3. **Access Dashboard:**
   - Open http://localhost:3000 in your browser
   - The dashboard will automatically connect to the backend

## Features Overview

### Email Management
- **Automatic Email Fetching**: Retrieves emails every 5 minutes
- **Smart Filtering**: Filters support-related emails
- **Priority Ranking**: Urgent, High, Normal, Low
- **Sentiment Analysis**: Positive, Negative, Neutral
- **Auto-Categorization**: Technical, Billing, Account, Feature, General

### AI Response Generation
- **Context-Aware Responses**: Considers email content and context
- **Sentiment-Adaptive**: Adjusts tone based on customer sentiment
- **Priority-Based**: Urgent emails get immediate attention
- **Professional Tone**: Maintains consistent, helpful communication

### Analytics Dashboard
- **Real-time Metrics**: Email volume, response rates, trends
- **Visual Charts**: Sentiment distribution, priority breakdown
- **Performance Tracking**: Response times, resolution rates
- **Trend Analysis**: Daily patterns and volume changes

## Troubleshooting

### Common Issues

**1. Email Connection Failed**
```
Error: Failed to connect to Gmail
```
- Verify Gmail credentials in `.env`
- Ensure App Password is correct
- Check if 2FA is enabled

**2. OpenAI API Error**
```
Error: OpenAI API key invalid
```
- Verify API key in `.env`
- Check if you have credits in your OpenAI account
- Ensure API key has proper permissions

**3. Frontend Connection Error**
```
Error: Cannot connect to backend
```
- Ensure backend is running on port 8000
- Check if `NEXT_PUBLIC_API_URL` is correct
- Verify CORS settings in backend

**4. Database Error**
```
Error: Database connection failed
```
- Check if SQLite file is writable
- Verify database path in `.env`
- Try deleting `ai_assistant.db` to reset

### Performance Optimization

**1. Email Processing**
- Adjust email fetch frequency in `backend/main.py`
- Limit number of emails processed per batch
- Use email filters to reduce processing load

**2. AI Response Generation**
- Implement response caching
- Use cheaper models for simple responses
- Batch process multiple emails

**3. Database Performance**
- Switch to PostgreSQL for production
- Add database indexes
- Implement connection pooling

## Production Deployment

### Backend Deployment
1. **Use Production WSGI Server**
   ```bash
   pip install gunicorn
   gunicorn backend.main:app -w 4 -k uvicorn.workers.UvicornWorker
   ```

2. **Set Up Production Database**
   ```env
   DATABASE_URL=postgresql://user:password@localhost/ai_assistant
   ```

3. **Configure Environment Variables**
   - Set production values in `.env`
   - Use environment variable injection
   - Enable SSL/TLS

### Frontend Deployment
1. **Build Production Bundle**
   ```bash
   cd frontend
   npm run build
   ```

2. **Deploy to Vercel/Netlify**
   - Connect GitHub repository
   - Configure build settings
   - Set environment variables

### Security Considerations
- Use environment variables for secrets
- Enable HTTPS in production
- Implement rate limiting
- Add authentication if needed
- Regular security updates

## Support

### Getting Help
1. Check this setup guide
2. Review error messages carefully
3. Check the API documentation at http://localhost:8000/docs
4. Open an issue on GitHub

### Common Commands
```bash
# Check Python version
python --version

# Check Node.js version
node --version

# Install dependencies
pip install -r requirements.txt
npm install

# Run demo
python demo.py

# Check logs
tail -f backend/logs/app.log
```

## Next Steps

1. **Customize AI Responses**: Modify prompts in `backend/services/ai_service.py`
2. **Add Email Templates**: Create response templates
3. **Integrate More Email Providers**: Add Outlook, Yahoo support
4. **Enhance Analytics**: Add more metrics and visualizations
5. **Add User Management**: Implement user authentication
6. **Scale Infrastructure**: Use cloud services for production

---

**Happy Coding! 🚀**

The AI Communication Assistant is designed to be flexible and extensible. Feel free to customize it according to your specific needs!
