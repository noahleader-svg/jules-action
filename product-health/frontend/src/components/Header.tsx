interface HeaderProps {
  role: string;
  setRole: (role: string) => void;
  date: string;
  setDate: (date: string) => void;
}

export function Header({ role, setRole, date, setDate }: HeaderProps) {
  return (
    <div className="flex justify-between items-center p-6 bg-white shadow-sm border-b">
      <div>
        <h1 className="text-2xl font-bold text-gray-800">Product Health Scorecard mock</h1>
      </div>
      <div className="flex gap-4 items-center">
        <div className="flex items-center gap-2">
            <span className="text-sm text-gray-600">View as:</span>
            <select
            value={role}
            onChange={(e) => setRole(e.target.value)}
            className="border border-gray-300 rounded-md px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500 bg-white"
            >
            <option value="Executive">Executive (Tier 1)</option>
            <option value="Sales VP">Sales VP (Tier 2)</option>
            <option value="Product Manager">Product Manager (Tier 3)</option>
            </select>
        </div>
        <div className="flex items-center gap-2">
            <span className="text-sm text-gray-600">As of:</span>
            <input
            type="date"
            value={date}
            onChange={(e) => setDate(e.target.value)}
            className="border border-gray-300 rounded-md px-3 py-2 text-sm focus:outline-none focus:ring-2 focus:ring-blue-500 bg-white"
            />
        </div>
      </div>
    </div>
  );
}
