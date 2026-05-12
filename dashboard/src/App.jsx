import React, { useState } from 'react';
import { 
  ShieldCheck, 
  Activity, 
  Lock, 
  AlertCircle, 
  BarChart3, 
  LayoutDashboard,
  Database,
  FileText,
  Search,
  Bell
} from 'lucide-react';
import { 
  LineChart, 
  Line, 
  XAxis, 
  YAxis, 
  CartesianGrid, 
  Tooltip, 
  ResponsiveContainer,
  AreaChart,
  Area
} from 'recharts';

const MOCK_TRAFFIC = [
  { time: '10:00', requests: 450, threats: 2 },
  { time: '10:05', requests: 520, threats: 0 },
  { time: '10:10', requests: 380, threats: 5 },
  { time: '10:15', requests: 650, threats: 1 },
  { time: '10:20', requests: 480, threats: 3 },
  { time: '10:25', requests: 550, threats: 0 },
];

const MOCK_LOGS = [
  { id: 1, time: '10:24:55', ip: '192.168.1.45', endpoint: 'GET /api/v1/data', status: '200 OK', type: 'SUCCESS' },
  { id: 2, time: '10:23:12', ip: '45.12.9.102', endpoint: 'POST /api/v1/data', status: '403 Forbidden', type: 'SQLI_DETECTED' },
  { id: 3, time: '10:21:05', ip: '10.0.0.5', endpoint: 'GET /api/v1/data', status: '429 Throttled', type: 'RATE_LIMIT' },
  { id: 4, time: '10:18:40', ip: '192.168.1.45', endpoint: 'GET /api/v1/auth', status: '200 OK', type: 'AUTH_VALID' },
];

function App() {
  const [activeView, setActiveView] = useState('dashboard');

  return (
    <div className="flex min-h-screen">
      {/* Sidebar */}
      <aside className="sidebar">
        <div className="flex items-center gap-2 mb-10 px-2">
          <ShieldCheck size={24} className="text-blue-400" />
          <span className="text-lg font-bold tracking-tight">CloudSentinel</span>
        </div>
        
        <nav className="space-y-1">
          <NavItem icon={<LayoutDashboard size={18} />} label="Overview" active={activeView === 'dashboard'} onClick={() => setActiveView('dashboard')} />
          <NavItem icon={<BarChart3 size={18} />} label="Analytics" active={activeView === 'analytics'} onClick={() => setActiveView('analytics')} />
          <NavItem icon={<FileText size={18} />} label="Audit Logs" active={activeView === 'logs'} onClick={() => setActiveView('logs')} />
          <NavItem icon={<Database size={18} />} label="Data Assets" />
          <div className="pt-4 pb-2 px-2 text-[10px] uppercase tracking-wider text-gray-500 font-bold">Security Administration</div>
          <NavItem icon={<Lock size={18} />} label="IAM Policies" />
          <NavItem icon={<Activity size={18} />} label="System Health" />
        </nav>
      </aside>

      {/* Main Content */}
      <main className="main-content">
        <header className="flex justify-between items-center mb-8">
          <div>
            <h2 className="text-2xl font-bold text-gray-800">Security Control Center</h2>
            <p className="text-sm text-gray-500">Real-time threat intelligence and API monitoring</p>
          </div>
          <div className="flex items-center gap-4">
            <div className="relative">
              <Search className="absolute left-3 top-1/2 -translate-y-1/2 text-gray-400" size={16} />
              <input 
                type="text" 
                placeholder="Search logs..." 
                className="pl-10 pr-4 py-2 border border-gray-200 rounded-md text-sm focus:outline-none focus:ring-2 focus:ring-blue-500 w-64"
              />
            </div>
            <button className="p-2 border border-gray-200 rounded-md hover:bg-gray-50 relative">
              <Bell size={18} className="text-gray-600" />
              <span className="absolute top-2 right-2 w-2 h-2 bg-red-500 rounded-full border-2 border-white"></span>
            </button>
          </div>
        </header>

        {/* Stats Grid */}
        <div className="grid grid-cols-1 md:grid-cols-4 gap-6 mb-8">
          <StatCard label="API Throughput" value="1.2M" subtext="Requests / 24h" trend="+8.4%" />
          <StatCard label="Security Blocks" value="1,204" subtext="Threats Mitigated" trend="-12%" danger />
          <StatCard label="Avg Response" value="48ms" subtext="P95 Latency" trend="-4ms" />
          <StatCard label="Auth Reliability" value="99.98%" subtext="Successful Logins" trend="+0.02%" />
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          {/* Main Chart */}
          <div className="lg:col-span-2 card">
            <div className="flex justify-between items-center mb-6">
              <h3 className="font-bold text-gray-700">Request Distribution</h3>
              <select className="text-xs border border-gray-200 rounded p-1">
                <option>Last 60 Minutes</option>
                <option>Last 24 Hours</option>
              </select>
            </div>
            <div className="h-[300px]">
              <ResponsiveContainer width="100%" height="100%">
                <AreaChart data={MOCK_TRAFFIC}>
                  <CartesianGrid strokeDasharray="3 3" vertical={false} stroke="#f0f0f0" />
                  <XAxis dataKey="time" axisLine={false} tickLine={false} tick={{fontSize: 12, fill: '#94a3b8'}} />
                  <YAxis axisLine={false} tickLine={false} tick={{fontSize: 12, fill: '#94a3b8'}} />
                  <Tooltip 
                    contentStyle={{ borderRadius: '8px', border: 'none', boxShadow: '0 4px 12px rgba(0,0,0,0.1)' }}
                  />
                  <Area type="monotone" dataKey="requests" stroke="#3182ce" fill="#ebf8ff" strokeWidth={2} />
                  <Area type="monotone" dataKey="threats" stroke="#e53e3e" fill="#fff5f5" strokeWidth={2} />
                </AreaChart>
              </ResponsiveContainer>
            </div>
          </div>

          {/* Audit Feed */}
          <div className="card">
            <h3 className="font-bold text-gray-700 mb-6">Real-time Audit Feed</h3>
            <div className="space-y-4">
              {MOCK_LOGS.map((log) => (
                <div key={log.id} className="pb-4 border-b border-gray-50 last:border-0">
                  <div className="flex justify-between items-start mb-1">
                    <span className="text-[11px] font-bold text-blue-600 uppercase tracking-tighter">{log.type}</span>
                    <span className="text-[10px] text-gray-400">{log.time}</span>
                  </div>
                  <div className="text-sm font-semibold text-gray-800">{log.endpoint}</div>
                  <div className="text-xs text-gray-500 mt-1 font-mono">{log.ip} • {log.status}</div>
                </div>
              ))}
            </div>
            <button className="w-full mt-4 py-2 text-sm text-blue-600 font-medium hover:underline">View All Audit Logs</button>
          </div>
        </div>
      </main>
    </div>
  );
}

function NavItem({ icon, label, active = false, onClick }) {
  return (
    <button 
      onClick={onClick}
      className={`w-full flex items-center gap-3 px-4 py-2.5 rounded-md text-sm font-medium transition-all ${
        active 
          ? 'bg-blue-600 text-white shadow-md' 
          : 'text-gray-400 hover:text-white hover:bg-gray-800'
      }`}
    >
      {icon}
      {label}
    </button>
  );
}

function StatCard({ label, value, subtext, trend, danger = false }) {
  return (
    <div className="card">
      <div className="text-xs font-bold text-gray-500 uppercase tracking-wider mb-2">{label}</div>
      <div className="flex items-baseline gap-2 mb-1">
        <span className="stat-value">{value}</span>
        <span className={`text-xs font-bold ${danger ? 'text-red-500' : 'text-green-600'}`}>{trend}</span>
      </div>
      <div className="text-[11px] text-gray-400 font-medium">{subtext}</div>
    </div>
  );
}

export default App;
