import "./globals.css";

export const metadata = {
  title: "Learning Platform",
  description: "Start your learning journey",
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body>{children}</body>
    </html>
  );
}
