# Tekisho AI Avatar System

A beautiful AI-powered avatar chat system with 3D background and smooth transitions.

## Features

- 🎨 **Beautiful 3D Background**: Animated geometric shapes and particles
- 🤖 **AI Avatar**: Interactive avatar that moves smoothly to the left when activated
- 💬 **Real-time Chat**: Message bar and transcript area on the right side
- 🔄 **Smooth Transitions**: Elegant animations between states
- 🚀 **Single Command Startup**: Run all services with one command

## Quick Start

### Option 1: Single Command (Recommended)
```bash
# Windows (Batch)
npm start

# Windows (PowerShell)
npm run start:ps
```

### Option 2: Manual Setup
```bash
# Install dependencies
npm run install:all

# Start all services
npm start
```

## Services

The system runs three main components:

1. **Frontend** (React + Vite): `http://localhost:5173`
   - Main website with avatar chat interface
   - Avatar Chat page: `http://localhost:5173/avatar-chat`

2. **Backend** (Flask): `http://localhost:5001`
   - API server for LiveKit token generation
   - CORS enabled for cross-origin requests

3. **AI Agent** (Python): Background service
   - LiveKit agent with Tavus avatar integration
   - Voice processing and AI responses

## File Structure

```
tekisho-ai-avatar/
├── website/
│   ├── src/
│   │   ├── pages/
│   │   │   └── AvatarChat.tsx    # Main avatar chat page
│   │   └── App.tsx               # Updated with new route
│   └── package.json
├── backend/
│   ├── server.py                 # Flask API server
│   ├── agent.py                  # AI agent with research capabilities
│   └── requirements.txt
├── start_all.bat                 # Windows batch startup script
├── start_all.ps1                 # PowerShell startup script
└── package.json                  # Root package with scripts
```

## Avatar Chat Interface

### Initial State
- Beautiful 3D background with animated elements
- Centered avatar placeholder
- "CHAT NOW" button to activate

### Active State
- Avatar smoothly moves to the left side
- Chat interface appears on the right
- Real-time message transcripts
- Input field for user messages

## 3D Background Features

- **Gradient Background**: Slate to purple gradient
- **Floating Shapes**: Animated geometric elements
- **Particle System**: 50 floating particles with random animations
- **Grid Pattern**: 3D grid overlay with hover effects
- **Smooth Animations**: CSS transitions and keyframe animations

## Environment Setup

Make sure you have the following environment variables in your `.env` file:

```env
# LiveKit Configuration
LIVEKIT_API_KEY=your_livekit_api_key
LIVEKIT_API_SECRET=your_livekit_secret
VITE_LIVEKIT_URL=your_livekit_url

# Tavus Avatar Configuration
REPLICA_ID=your_replica_id
PERSONA_ID=your_persona_id
TAVUS_API_KEY=your_tavus_api_key
```

## Development

### Frontend Development
```bash
cd website
npm run dev
```

### Backend Development
```bash
cd backend
python server.py
```

### AI Agent Development
```bash
cd backend
python agent.py
```

## Customization

### Avatar Appearance
Edit `AvatarChat.tsx` to customize:
- Avatar size and position
- Colors and gradients
- Animation timing
- Background elements

### Chat Interface
Modify the chat components:
- Message styling
- Input field design
- Transcript layout
- Response formatting

### 3D Background
Customize the background in `AvatarChat.tsx`:
- Color schemes
- Animation patterns
- Particle count
- Shape designs

## Troubleshooting

### Common Issues

1. **Port Already in Use**
   - Frontend: Change port in `website/vite.config.ts`
   - Backend: Change port in `backend/server.py`

2. **Dependencies Missing**
   ```bash
   npm run install:all
   ```

3. **Environment Variables**
   - Ensure `.env` file exists in backend directory
   - Check all required API keys are set

4. **CORS Issues**
   - Backend has CORS enabled for all origins
   - Check browser console for specific errors

### Logs and Debugging

- **Frontend**: Check browser console
- **Backend**: Check terminal output
- **Agent**: Check agent logs in terminal

## Production Deployment

### Build for Production
```bash
npm run build
```

### Environment Variables for Production
- Set production API keys
- Configure proper CORS origins
- Set up SSL certificates for HTTPS

## Support

For issues or questions:
1. Check the troubleshooting section
2. Review the console logs
3. Ensure all dependencies are installed
4. Verify environment variables are set correctly

## License

This project is part of the Tekisho AI platform.

