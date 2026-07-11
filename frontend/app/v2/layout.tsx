import V2Sidebar from '@/components/layout/V2Sidebar';

export default function V2Layout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <div style={{ display: 'flex', minHeight: '100vh', width: '100%' }}>
      <V2Sidebar />
      <div style={{ flex: 1, position: 'relative', overflowY: 'auto' }}>
        {children}
      </div>
    </div>
  );
}

