# Giwi - Real-Time Body Movement Tracking

Giwi is a web application that tracks and visualizes body movements in real-time using a webcam. The application leverages modern web technologies to provide a seamless user experience.

## Features

- Real-time body movement tracking using webcam
- Visualization of movements with interactive charts
- User authentication and profile management
- History of tracked movements
- Responsive design for various devices

## Tech Stack

- **Frontend**: React, Vite, Tailwind CSS
- **Backend**: FastAPI (Python 3.11)
- **Database**: PostgreSQL
- **Real-time Communication**: WebSockets
- **Caching**: Redis

## Getting Started

### Prerequisites

- Node.js (v18 or later)
- Python 3.11
- PostgreSQL
- Redis

### Installation

1. Clone the repository:

```bash
git clone https://github.com/yourusername/giwi.git
cd giwi
```

2. Install frontend dependencies:

```bash
cd frontend
npm install
```

3. Install backend dependencies:

```bash
cd ../backend
pip install -r requirements.txt
```

4. Set up environment variables:

Create a `.env` file in the `backend` directory with the following variables:

```env
DATABASE_URL=postgresql://username:password@localhost:5432/giwi
REDIS_URL=redis://localhost:6379
SECRET_KEY=your-secret-key
```

5. Run database migrations:

```bash
alembic upgrade head
```

6. Start the backend server:

```bash
uvicorn main:app --reload
```

7. Start the frontend development server:

```bash
cd ../frontend
npm run dev
```

## Usage

1. Open your browser and navigate to `http://localhost:3000`
2. Sign up or log in to your account
3. Allow the application to access your webcam
4. Start tracking your body movements in real-time
5. View your movement history and visualizations

## Contributing

Contributions are welcome! Please read the [contributing guidelines](CONTRIBUTING.md) before getting started.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.