// Variables used by Scriptable.
// icon-color: deep-blue; icon-glyph: mosque;
// Ezan Vakti: kendini siteden yeniler, internet yoksa telefondaki sürümle çalışır
const f=FileManager.local(),y=f.joinPath(f.documentsDirectory(),'ezan-widget.js');
const eski=!f.fileExists(y)||Date.now()-f.modificationDate(y)>864e5;/* güncelleme günde bir bakılır */
if(!config.runsInNotification&&(eski||config.runsInApp))try{const r=new Request('__SITE__widget.js');r.timeoutInterval=8;const t=await r.loadString();if(r.response.statusCode===200&&t.startsWith('//EZAN'))f.writeString(y,t)}catch(e){}
await importModule(y)();
