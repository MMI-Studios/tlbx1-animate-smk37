const status=document.getElementById('status');
try{
 const response=await fetch('./legacy-factory.json');if(!response.ok)throw Error('Archive unavailable');
 const archive=await response.json();
 for(const patch of archive.patches){
  const button=document.createElement('button');button.textContent='Download '+patch.name;
  button.onclick=async()=>{try{
   const compressed=Uint8Array.from(atob(patch.gzip),c=>c.charCodeAt(0));
   const bytes=await new Response(new Blob([compressed]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();
   const hash=[...new Uint8Array(await crypto.subtle.digest('SHA-256',bytes))].map(x=>x.toString(16).padStart(2,'0')).join('');
   if(bytes.byteLength!==patch.bytes||hash!==patch.sha256)throw Error('Archive verification failed');
   const url=URL.createObjectURL(new Blob([bytes],{type:'application/octet-stream'})),a=document.createElement('a');
   a.href=url;a.download=patch.name.toLowerCase().replaceAll(' ','-')+'.animate';a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);
   status.textContent=patch.name+' downloaded. Import it in the simulator to restore its sound and sequence.';
  }catch(error){status.textContent=error.message;}};
  document.getElementById('sounds').append(button);
 }
}catch(error){status.textContent=error.message;}

