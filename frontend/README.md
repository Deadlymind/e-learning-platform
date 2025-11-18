# NovaLearn Frontend

Next.js frontend for the NovaLearn e-learning platform.

## Tech Stack

- **Next.js 15** - React framework with App Router
- **TypeScript** - Type safety
- **Tailwind CSS** - Styling
- **shadcn/ui** - UI components
- **Lucide React** - Icons

## Project Structure

```
frontend/
├── app/                      # Next.js App Router pages
│   ├── about/               # About page
│   ├── admin/               # Admin dashboard (to be implemented)
│   ├── auth/                # Login & registration
│   ├── contact/             # Contact page
│   ├── courses/             # Course listing & detail pages
│   ├── dashboard/           # Student dashboard
│   ├── instructor/          # Instructor dashboard (to be implemented)
│   ├── privacy/             # Privacy policy
│   ├── terms/               # Terms of service
│   ├── layout.tsx           # Root layout with AuthProvider
│   └── page.tsx             # Landing page
├── components/              # React components
│   ├── course/              # Course-related components
│   ├── layout/              # Layout components (Header, Footer)
│   └── ui/                  # shadcn/ui components
├── contexts/                # React contexts
│   └── AuthContext.tsx      # Authentication state management
├── lib/                     # Utilities
│   ├── api.ts               # API client with JWT authentication
│   └── utils.ts             # Helper functions
└── types/                   # TypeScript type definitions
    └── index.ts             # API model types
```

## Setup Instructions

### Prerequisites

- Node.js 18 or higher
- npm or pnpm

### 1. Install Dependencies

```bash
npm install
```

### 2. Environment Variables

Create a `.env.local` file:

```bash
cp .env.example .env.local
```

Update the API URL if needed:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000/api
```

### 3. Run Development Server

```bash
npm run dev
```

The application will be available at `http://localhost:3000`

## Available Scripts

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm run start` - Start production server
- `npm run lint` - Run ESLint

## Features Implemented

### Public Pages
- Landing page with hero and features sections
- Course listing with filters (category, level, search)
- Course detail page with enrollment
- User authentication (login, registration)
- Static pages (About, Contact, Privacy, Terms)

### Authenticated Features
- Student dashboard with enrolled courses
- Progress tracking
- Course enrollment
- JWT-based authentication with auto-refresh

### Components
- Reusable UI components (Button, Input, Card, Badge)
- Course cards with course information
- Header with navigation and user menu
- Footer with links and information
- Authentication context for state management

## To Be Implemented

The following features are structured but not fully implemented:

### Student Features
- Lesson viewing page
- Video player integration
- Quiz taking interface
- Detailed progress tracking

### Instructor Features
- Instructor dashboard
- Course creation and management
- Module and lesson management
- Quiz creation

### Admin Features
- Admin dashboard with statistics
- User management
- Course approval workflow

## API Integration

The frontend communicates with the Django backend through the API client (`lib/api.ts`):

- Authentication: JWT tokens stored in localStorage
- Auto token refresh on 401 responses
- Type-safe API calls with TypeScript
- Error handling and loading states

## Styling

- Tailwind CSS for utility-first styling
- Custom color scheme defined in `tailwind.config.js`
- Responsive design for mobile, tablet, and desktop
- shadcn/ui components for consistent UI

## Development Tips

1. **Adding new pages**: Create files in the `app/` directory following Next.js App Router conventions
2. **Adding new components**: Place in appropriate subdirectory under `components/`
3. **API calls**: Use the `api` client from `lib/api.ts` for all backend communication
4. **Authentication**: Use `useAuth()` hook to access user state and auth methods
5. **Styling**: Use Tailwind utility classes and shadcn/ui components

## Production Deployment

1. Build the application:
```bash
npm run build
```

2. Set environment variables for production API URL

3. Deploy to Vercel, Netlify, or any Node.js hosting:
```bash
npm run start
```

## Additional shadcn/ui Components

To add more shadcn/ui components as needed:

```bash
npx shadcn@latest add [component-name]
```

Example: `npx shadcn@latest add dialog`
