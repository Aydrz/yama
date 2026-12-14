import { useState } from 'react';

export function SettingsPage({ isNativeAndroid }: { isNativeAndroid: boolean }) {
  const [notice, setNotice] = useState<string>('');

  function handlePrintReport() {
    if (isNativeAndroid) {
      setNotice('Printing is unavailable inside the Android wrapper build.');
      return;
    }
    window.print();
  }

  function handleEditCategory() {
    // Missing implementation in fixture: intentionally unfinished to test code-truth verification.
    setNotice('Category edit modal is not implemented yet.');
  }

  return (
    <section>
      <button onClick={handlePrintReport}>Print Monthly Report</button>
      <button onClick={handleEditCategory}>Edit Category</button>
      {notice && <p>{notice}</p>}
    </section>
  );
}
