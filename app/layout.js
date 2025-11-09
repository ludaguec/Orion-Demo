import './globals.css';

export const metadata = {
  title: 'Orion - Enterprise Reasoning Layer',
  description: 'Ask questions across your entire enterprise data',
};

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
