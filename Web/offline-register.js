(function(){
 if(!('serviceWorker' in navigator)||!/^https?:$/.test(location.protocol))return;
 window.casebookWorker=navigator.serviceWorker.register('sw.js',{scope:'./',updateViaCache:'none'}).then(r=>{r.update().catch(()=>{});return r}).catch(e=>{console.warn('Casebook offline registration:',e);return null});
})();
