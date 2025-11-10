import './globals.css'

export const metadata = {
  title: 'Orion - AI Business Intelligence Assistant',
  description: 'AI-powered business intelligence dashboard',
}

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  )
}
