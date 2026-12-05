import { Route, Routes } from 'react-router-dom';
import { ShellHeader } from './components/layout/ShellHeader';
import { HomePage } from './pages/HomePage';

export function App() {
  return (
    <div className="min-h-screen bg-slate-50 text-slate-900">
      <ShellHeader />
      <main className="p-6">
        <Routes>
          <Route path="/" element={<HomePage />} />
          <Route path="*" element={<HomePage />} />
        </Routes>
      </main>
    </div>
  );
}

export default App;
