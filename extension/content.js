(function(){
  const sleep = (ms)=>new Promise(r=>setTimeout(r,ms));
  // simple demo action: log title after a short wait
  async function run(){
    await sleep(300);
    console.log('[Campaign Automator] Page title:', document.title);
  }
  run();
})();
