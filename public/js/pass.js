// /p/<code>: shows only the code from the address. No lookup, no personal details.
const m = /^\/p\/([0-9A-Za-z]{8})$/.exec(location.pathname);
if (m) {
  const to = `/my-invitations#pass=${m[1].toUpperCase()}`; document.getElementById('host').href = to;
  try { if (localStorage.getItem('ny-door')) location.replace(to); } catch { /* no storage: the link below still works */ }   // this phone was used at the door
  document.getElementById('code').textContent = m[1].toUpperCase().replace(/(.{4})/, '$1 ');
}
