const API_PULL = 'http://localhost:8000/api/runs/'; // replace with jobs endpoint later
chrome.alarms.create('poll', { periodInMinutes: 1 });

chrome.alarms.onAlarm.addListener(async (alarm) => {
  if (alarm.name !== 'poll') return;
  try {
    const res = await fetch(API_PULL);
    await res.json(); // placeholder; wire to real jobs
    // open a tab to demonstrate background action
    // chrome.tabs.create({ url: 'https://example.com', active: false });
  } catch (e) {
    console.error('poll error', e);
  }
});
