import { useEffect, useState } from 'react';
import { Header } from './components/Header';
import { ScorecardTable } from './components/ScorecardTable';
import type { Launch } from './types';
import './index.css';

function App() {
  const [role, setRole] = useState("Executive");
  const [date, setDate] = useState(new Date().toISOString().split('T')[0]);
  const [launches, setLaunches] = useState<Launch[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    const fetchData = async () => {
        setLoading(true);
        try {
            const response = await fetch('/api/health-scorecard');
            if (response.ok) {
                const data = await response.json();
                setLaunches(data);
            } else {
                console.error("Failed to fetch data");
            }
        } catch (error) {
            console.error("Error fetching data:", error);
        } finally {
            setLoading(false);
        }
    };
    fetchData();
  }, [role, date]);

  return (
    <div className="min-h-screen bg-gray-100 font-sans text-gray-900">
      <Header role={role} setRole={setRole} date={date} setDate={setDate} />
      <main className="container mx-auto py-8">
        {loading ? (
            <div className="flex justify-center p-12 text-gray-500">Loading metrics...</div>
        ) : (
            <ScorecardTable launches={launches} />
        )}
      </main>
    </div>
  );
}

export default App;
