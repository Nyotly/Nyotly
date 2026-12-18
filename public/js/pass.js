// /p/<code>: shows only the code from the address. No lookup, no personal details.
const m = /^\/p\/([0-9A-Za-z]{8})$/.exec(location.pathname);
if (m) document.getElementById('code').textContent = m[1].toUpperCase().replace(/(.{4})/, '$1 ');
