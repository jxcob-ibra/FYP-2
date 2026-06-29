# SecureStego Frontend

A professional cybersecurity dashboard for secure steganography operations. This application provides a modern, responsive interface for hiding and extracting encrypted messages within images, videos, audio, and documents.

## 🎨 Design Philosophy

The frontend is designed to feel like a professional cybersecurity application rather than a traditional website. Key design principles:

- **Dashboard Layout**: Two-column responsive grid for desktop, vertical stack for mobile
- **Cybersecurity Aesthetic**: Dark theme with slate/charcoal colors and cyan/purple accents
- **Professional Components**: Card-based UI with glass morphism effects
- **Minimal Scrolling**: Entire workflow visible on single screen when possible
- **Status Indicators**: Clear visual feedback for all operations
- **Error Handling**: React Error Boundary prevents blank white screens

## 🏗️ Architecture

### Component Structure

```
src/
├── components/
│   ├── common/              # Reusable base components
│   │   ├── Card.jsx         # Card container with variants
│   │   ├── Button.jsx       # Button with multiple variants
│   │   ├── Input.jsx        # Input field with validation
│   │   ├── Textarea.jsx     # Textarea with character counter
│   │   ├── PasswordInput.jsx # Password input with strength indicator
│   │   ├── StatusBadge.jsx  # Status indicator badges
│   │   ├── CapacityIndicator.jsx # Capacity progress bar
│   │   ├── Loader.jsx       # Loading spinner
│   │   └── ErrorBoundary.jsx # Error boundary for crash prevention
│   ├── layout/              # Layout components
│   │   ├── DashboardLayout.jsx # Main layout wrapper
│   │   ├── DashboardHeader.jsx  # Navigation header
│   │   └── DashboardFooter.jsx  # Footer with security info
│   └── dashboard/           # Dashboard-specific components
│       ├── UploadCard.jsx   # File upload with drag-and-drop
│       ├── PasswordCard.jsx # Password input with requirements
│       ├── MediaInfoCard.jsx # Media file information display
│       ├── MessageCard.jsx  # Message input with capacity
│       ├── ActionCard.jsx   # Primary action buttons
│       └── ResultCard.jsx   # Operation results display
├── pages/                   # Page components
│   ├── Landing.jsx          # Landing page
│   ├── DashboardHome.jsx    # Dashboard overview
│   ├── HideMessage.jsx      # Hide message workflow
│   ├── ExtractMessage.jsx   # Extract message workflow
│   └── About.jsx            # About page with comprehensive documentation
├── services/                # API service layer
│   ├── apiService.js        # API communication
│   ├── encryptionService.js # Encryption utilities
│   └── index.js             # Service exports
├── App.jsx                  # Main app component with routing
├── main.jsx                 # Entry point
└── index.css                # Global styles
```

### Layout System

The application uses a responsive dashboard layout:

**Desktop (Large Screens)**
- Two-column grid layout
- Left panel: Upload, Password, Media Info
- Right panel: Message, Action, Results
- Fixed header with navigation
- Fixed footer with security indicators

**Tablet**
- Responsive grid adapts to screen size
- Components may stack when necessary
- Maintains consistent spacing

**Mobile**
- Vertical stack layout
- Order: Upload → Password → Message → Action → Result
- Optimized for touch interaction

### Routing

The application uses React Router v6 with the following routes:

- `/` - Landing page (no layout wrapper)
- `/dashboard` - Dashboard home (with layout)
- `/hide` - Hide message workflow (with layout)
- `/extract` - Extract message workflow (with layout)
- `/about` - About page (with layout)

All routes except `/` use the `DashboardLayout` component which provides the header, footer, and responsive grid.

## 🎨 Color System

### Primary Colors

- **Background**: `slate-950` (#020617) - Near-black
- **Cards**: `slate-900/50` - Semi-transparent dark
- **Borders**: `slate-800/50` - Subtle borders

### Accent Colors

- **Cyber Accent**: `#00f0ff` - Electric cyan (primary actions)
- **Cyber Purple**: `#7c3aed` - Deep purple (secondary)
- **Cyber Pink**: `#ec4899` - Pink (highlight)
- **Cyber Green**: `#10b981` - Green (success)

### Semantic Colors

- **Success**: Cyber green
- **Warning**: Amber/yellow
- **Error**: Red
- **Info**: Cyan

## 🧩 Component Usage

### Base Components

#### Card
```jsx
import Card from '../components/common/Card';

<Card variant="default" hover>
  <h3>Card Title</h3>
  <p>Card content</p>
</Card>
```

**Variants**: `default`, `elevated`, `bordered`

#### Button
```jsx
import Button from '../components/common/Button';

<Button variant="primary" size="md" icon={Lock} onClick={handleClick}>
  Button Text
</Button>
```

**Variants**: `primary`, `secondary`, `outline`, `danger`, `ghost`
**Sizes**: `sm`, `md`, `lg`

#### Input
```jsx
import Input from '../components/common/Input';

<Input
  label="Field Label"
  value={value}
  onChange={handleChange}
  placeholder="Placeholder text"
  icon={Icon}
  error={errorMessage}
/>
```

#### PasswordInput
```jsx
import PasswordInput from '../components/common/PasswordInput';

<PasswordInput
  label="Password"
  value={password}
  onChange={handleChange}
  showStrength={true}
/>
```

#### Textarea
```jsx
import Textarea from '../components/common/Textarea';

<Textarea
  label="Message"
  value={message}
  onChange={handleChange}
  maxLength={10000}
  rows={6}
/>
```

### Dashboard Components

#### UploadCard
```jsx
import UploadCard from '../components/dashboard/UploadCard';

<UploadCard
  file={selectedFile}
  onFileSelect={setFile}
  label="Upload Media File"
  accept="image/*,video/*"
/>
```

#### PasswordCard
```jsx
import PasswordCard from '../components/dashboard/PasswordCard';

<PasswordCard
  password={password}
  onChange={handleChange}
  label="Encryption Password"
  showStrength={true}
/>
```

#### MessageCard
```jsx
import MessageCard from '../components/dashboard/MessageCard';

<MessageCard
  message={message}
  onChange={handleChange}
  label="Secret Message"
  maxLength={10000}
  availableKB={availableCapacity}
/>
```

#### ActionCard
```jsx
import ActionCard from '../components/dashboard/ActionCard';

<ActionCard
  actionType="embed"
  disabled={!isFormValid}
  loading={isProcessing}
  onAction={handleAction}
  status="ready"
/>
```

#### ResultCard
```jsx
import ResultCard from '../components/dashboard/ResultCard';

<ResultCard
  show={showResult}
  type="embed"
  data={resultData}
  onDownload={handleDownload}
  onReset={handleReset}
/>
```

## � About Page

The About page (`/about`) provides comprehensive documentation about the platform:

### Sections Included

1. **Project Overview** - Explanation of the steganography system
2. **Supported Media Formats** - Images, Videos, Audio, Documents
3. **Steganography Algorithms** - Detailed explanation of each algorithm:
   - Images: Edge-Based LSB Steganography
   - Videos: Randomized Frame LSB Steganography
   - Audio: Randomized LSB Steganography
   - PDF: Hybrid Dual-Layer Steganography
   - TXT: Randomized Invisible Character Steganography
4. **Encryption Layer** - Argon2id KDF and AES-256-GCM details
5. **Platform Verification** - File signature verification
6. **Technology Stack** - Frontend, Backend, Cryptography, Media Processing
7. **Security Features** - Password-based encryption, authenticated encryption, etc.
8. **System Workflows** - Visual embedding and extraction workflows
9. **Privacy Notice** - Local processing guarantee

## �🚀 Getting Started

### Prerequisites

- Node.js 18+ 
- npm or yarn

### Installation

```bash
# Install dependencies
npm install

# Start development server
npm run dev

# Build for production
npm run build

# Preview production build
npm run preview
```

### Environment Variables

Copy `.env.example` to `.env` and configure:

```env
VITE_API_URL=http://localhost:8000
```

## 🎯 Features

### Hide Message Workflow
1. Upload image or video file
2. Set encryption password with strength indicator
3. Enter secret message with capacity tracking
4. Click "Embed Message" to encrypt and hide
5. Download stego file with statistics

### Extract Message Workflow
1. Upload stego file containing hidden message
2. Enter decryption password
3. Click "Extract Message" to reveal
4. View extracted message with copy option
5. View steganography statistics

### Security Features
- AES-256-GCM encryption
- Argon2id key derivation
- Edge-based LSB steganography
- Local processing (no server storage)
- Password strength validation
- Platform signature verification

## 🎨 Customization

### Theme Colors

Modify `tailwind.config.js` to customize colors:

```javascript
theme: {
  extend: {
    colors: {
      cyber: {
        accent: '#00f0ff',    // Primary accent
        purple: '#7c3aed',    // Secondary accent
        pink: '#ec4899',      // Highlight
        green: '#10b981',     // Success
      }
    }
  }
}
```

### Component Styling

Global styles are in `index.css`. Component-specific styles use Tailwind utility classes.

### Adding New Cards

1. Create component in `src/components/dashboard/`
2. Use Card wrapper for consistent styling
3. Follow existing component patterns
4. Add props documentation

### Adding New Pages

1. Create component in `src/pages/`
2. Add route in `App.jsx`
3. Add navigation link in `DashboardHeader.jsx`
4. Use DashboardLayout wrapper for dashboard pages

## 📱 Responsive Behavior

The application is fully responsive:

- **Desktop (>1024px)**: Two-column dashboard layout
- **Tablet (768-1024px)**: Adaptive grid
- **Mobile (<768px)**: Vertical stack

## 🔧 Development

### Code Quality

- Components are self-contained and reusable
- Props are documented with JSDoc comments
- State management uses React hooks
- API calls are in service layer
- Error handling with user-friendly messages
- React Error Boundary prevents blank screens

### Performance

- Lazy loading for routes
- Memoized components where appropriate
- Optimized re-renders
- Efficient state updates

### Accessibility

- High contrast colors
- Keyboard navigation support
- Screen reader labels
- Focus indicators
- ARIA attributes

## 🔌 Backend Communication

The frontend communicates with the backend via REST API:

### API Endpoints

- `POST /api/encrypt` - Encrypt message
- `POST /api/decrypt` - Decrypt message
- `POST /api/stego/embed` - Embed in image
- `POST /api/stego/extract` - Extract from image
- `POST /api/video/embed` - Embed in video
- `POST /api/video/extract` - Extract from video

### Service Layer

All API calls are handled by the service layer in `src/services/`:

- `apiService.js` - HTTP request handling
- `encryptionService.js` - Encryption utilities
- `index.js` - Service exports

## 📄 License

This project is part of a Final Year Project for cybersecurity studies.

## 🤝 Contributing

This is a student project. Contributions are welcome but please follow the existing code style and component patterns.
