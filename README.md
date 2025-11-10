# Orion - AI Business Intelligence Assistant

A modern, AI-powered business intelligence dashboard built with Next.js 14 and Tailwind CSS.

## Features

- **Dark-themed Dashboard**: Professional, clean interface optimized for extended use
- **Interactive Chat Interface**: Ask questions and get AI-powered insights
- **Real-time Metrics**: View key business metrics with dynamic data visualization
- **Sidebar Navigation**: Easy access to Dashboard, Insights, and Settings
- **Mock AI Responses**: Simulated AI assistant for demonstration purposes
- **Responsive Design**: Works seamlessly across all device sizes

## Getting Started

### Prerequisites

- Node.js 18+ installed
- npm or yarn package manager

### Installation

1. Install dependencies:
```bash
npm install
```

2. Run the development server:
```bash
npm run dev
```

3. Open [http://localhost:3000](http://localhost:3000) in your browser

### Building for Production

```bash
npm run build
npm start
```

## Deployment to Vercel

### Option 1: Deploy via Vercel CLI

```bash
npm install -g vercel
vercel
```

### Option 2: Deploy via Vercel Dashboard

1. Push this project to GitHub
2. Go to [vercel.com](https://vercel.com)
3. Click "New Project"
4. Import your GitHub repository
5. Vercel will auto-detect Next.js settings
6. Click "Deploy"

### Vercel Configuration

- **Framework Preset**: Next.js
- **Build Command**: `npm run build`
- **Output Directory**: `.next`
- **Install Command**: `npm install`

## Project Structure

```
orion-ai-dashboard/
├── app/
│   ├── globals.css          # Global styles and Tailwind imports
│   ├── layout.js            # Root layout component
│   └── page.js              # Main dashboard page
├── components/
│   ├── ChatArea.js          # AI chat interface
│   ├── InsightCards.js      # Metric cards with random data
│   └── Sidebar.js           # Navigation sidebar
├── public/                  # Static assets
├── next.config.js           # Next.js configuration
├── tailwind.config.js       # Tailwind CSS configuration
├── postcss.config.js        # PostCSS configuration
└── package.json             # Dependencies and scripts
```

## Technologies Used

- **Next.js 14**: React framework for production
- **React 18**: UI library
- **Tailwind CSS**: Utility-first CSS framework
- **JavaScript**: No TypeScript for simplicity

## Features Demo

### Dashboard
- View key business metrics
- Interactive chat with AI assistant
- Real-time metric cards

### Insights
- Detailed business analysis
- Recent insights timeline
- Performance indicators

### Settings
- User preferences
- Data source connections
- Configuration options

## License

MIT License - feel free to use this project for your own purposes.

## Support

For issues or questions, please open an issue on the GitHub repository.
