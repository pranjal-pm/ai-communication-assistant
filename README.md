# AI-Powered Communication Assistant

A comprehensive email management system that uses AI to automatically categorize, prioritize, and respond to customer support emails.

## Features

### Core Functionality
- **Email Retrieval**: Automatically fetch emails from Gmail/IMAP accounts
- **Smart Filtering**: Filter support-related emails based on keywords
- **AI Categorization**: Automatically categorize emails by type (technical, billing, account, etc.)
- **Sentiment Analysis**: Analyze email sentiment (positive, negative, neutral)
- **Priority Ranking**: Automatically determine email priority (urgent, high, normal, low)
- **AI Response Generation**: Generate context-aware responses using OpenAI GPT
- **Email Sending**: Send responses directly from the dashboard

### Dashboard Features
- **Email Management**: View, filter, and manage all support emails
- **Analytics**: Comprehensive analytics and statistics
- **Real-time Updates**: Automatic email refresh and processing
- **Interactive Charts**: Visual representation of email data
- **Response Management**: Review and edit AI-generated responses

## Tech Stack

### Backend
- **FastAPI**: Modern Python web framework
- **SQLAlchemy**: Database ORM
- **SQLite**: Database (easily configurable for PostgreSQL)
- **OpenAI GPT**: AI response generation
- **Transformers**: Sentiment analysis
- **IMAP/SMTP**: Email handling

### Frontend
- **Next.js 14**: React framework with App Router
- **TypeScript**: Type-safe development
- **Tailwind CSS**: Utility-first CSS framework
- **Recharts**: Data visualization
- **Lucide React**: Icon library

## Installation

### Prerequisites
- Python 3.8+
- Node.js 18+
- Gmail account with App Password
- OpenAI API key

### Backend Setup

1. Navigate to the backend directory:
```bash
cd backend
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r ../requirements.txt
```

4. Create environment file:
```bash
cp ../env.example .env
```

5. Configure environment variables in `.env`:
```env
EMAIL_ADDRESS=your-email@gmail.com
EMAIL_PASSWORD=your-app-password
OPENAI_API_KEY=your-openai-api-key
```

6. Run the backend server:
```bash
python main.py
```

The API will be available at `http://localhost:8000`

### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Run the development server:
```bash
npm run dev
```

The application will be available at `http://localhost:3000`

## Configuration

### Gmail Setup
1. Enable 2-Factor Authentication on your Gmail account
2. Generate an App Password:
   - Go to Google Account settings
   - Security → 2-Step Verification → App passwords
   - Generate a password for "Mail"
3. Use this password in the `EMAIL_PASSWORD` environment variable

### OpenAI Setup
1. Get an API key from [OpenAI](https://platform.openai.com/api-keys)
2. Add it to your `.env` file as `OPENAI_API_KEY`

## Usage

### Email Processing
1. The system automatically fetches emails every 5 minutes
2. Emails are filtered based on support-related keywords
3. AI analyzes sentiment, priority, and category
4. Responses are generated automatically

### Dashboard
1. **Emails Tab**: View and manage all support emails
   - Filter by priority, sentiment, or status
   - Sort by date, priority, or sentiment
   - Click on emails to view details and respond

2. **Analytics Tab**: View comprehensive analytics
   - Email volume statistics
   - Sentiment and priority distributions
   - Response time metrics
   - Trend analysis

### Responding to Emails
1. Select an email from the list
2. Review the AI-generated response
3. Edit the response if needed
4. Send the response directly from the dashboard

## API Endpoints

### Emails
- `GET /emails` - Get filtered emails
- `GET /emails/{id}` - Get email details
- `POST /emails/{id}/respond` - Send response
- `POST /emails/refresh` - Manually refresh emails

### Analytics
- `GET /analytics` - Get analytics data

## Architecture

### Backend Architecture
```
backend/
├── main.py                 # FastAPI application
├── database.py            # Database configuration
├── models.py              # SQLAlchemy models
├── schemas.py             # Pydantic schemas
└── services/
    ├── email_service.py   # Email handling
    ├── ai_service.py      # AI processing
    └── analytics_service.py # Analytics
```

### Frontend Architecture
```
frontend/
├── app/
│   ├── layout.tsx         # Root layout
│   ├── page.tsx           # Main dashboard
│   └── globals.css        # Global styles
├── components/
│   ├── EmailList.tsx      # Email list component
│   ├── EmailDetail.tsx    # Email detail component
│   └── AnalyticsDashboard.tsx # Analytics component
└── types/
    └── index.ts           # TypeScript types
```

## AI Features

### Sentiment Analysis
- Uses Hugging Face transformers model
- Analyzes email content for emotional tone
- Categorizes as positive, negative, or neutral

### Priority Determination
- Keyword-based analysis
- Considers urgency indicators
- Analyzes writing style and tone

### Response Generation
- Context-aware responses using OpenAI GPT
- Considers email category and sentiment
- Maintains professional tone
- Includes relevant information

## Security

- Environment variables for sensitive data
- Secure email authentication
- Input validation and sanitization
- CORS protection

## Deployment

### Backend Deployment
1. Use a production WSGI server (Gunicorn)
2. Set up a production database (PostgreSQL)
3. Configure environment variables
4. Set up SSL certificates

### Frontend Deployment
1. Build the production bundle:
```bash
npm run build
```
2. Deploy to Vercel, Netlify, or similar platform
3. Configure environment variables

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

This project is licensed under the MIT License.

## Support

For support and questions, please open an issue on GitHub.
