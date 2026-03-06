import React from "react";
import { LeftPanel } from "./LeftPanel";
import { MainPanel } from "./MainPanel";

export const AppShell: React.FC = () => {
  return (
    <div className="flex h-screen overflow-hidden bg-anthracite-50 dark:bg-navy-900">
      {/* Sol Panel — %30 */}
      <aside className="w-80 flex-shrink-0 border-r border-anthracite-200 dark:border-navy-700 bg-white dark:bg-navy-800 flex flex-col">
        <LeftPanel />
      </aside>

      {/* Ana Panel — %70 */}
      <main className="flex-1 flex flex-col min-w-0">
        <MainPanel />
      </main>
    </div>
  );
};
