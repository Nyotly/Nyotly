// NYOTLY Journal — article text format → safe HTML. Shared by the Worker (public pages) and the admin editor (preview),
// so what an editor previews is exactly what is published.
// Safety: raw HTML is never passed through. Every character of text is escaped; links allow only https:, mailto:, / and #.
//
// Format (Markdown subset + a few editorial blocks):
//   ## Heading / ### Sub-heading      paragraphs, **bold**, *italic*, [link](/path), `code`
//   - list / 1. list / - [ ] checklist / > quote / --- rule / | table | rows |
//   :::answer  Short answer box (the concise answer near the top)      :::
//   :::tip / :::note / :::caution       side notes                      :::
//   :::wording Title                     a ready-to-use message card     :::
//   :::faq     Q: question / A: answer lines                           :::
//   :::sources - [Title](https://…) — what it supports                  :::
//   ::designs wedding                    live NYOTLY designs for an occasion (filled in by the server)

const ESC = { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' };
export const escHtml = s => String(s ?? '').replace(/[&<>"']/g, c => ESC[c]);
export const slugify = s => String(s).normalize('NFKD').replace(/[\u0300-\u036f’']/g, '').replace(/&/g, 'and').toLowerCase().replace(/[^a-z0-9\u0900-\u097f]+/g, '-').replace(/^-|-$/g, '').slice(0, 70);

export function safeHref(u) {
  u = String(u || '').trim();
  if (/^(https:\/\/|mailto:)/i.test(u)) return u;
  if (/^\/(?!\/)/.test(u) || /^#[\w-]+$/.test(u)) return u;
  return null;
}

/** inline: escape first, then apply a few marks (on the escaped text, so no HTML can be injected) */
export function inline(s) {
  const codes = [];
  let t = escHtml(s).replace(/`([^`]+)`/g, (_, c) => { codes.push(c); return `\u0000${codes.length - 1}\u0000`; });
  t = t.replace(/\[([^\]]+)\]\(([^)\s]+)\)/g, (m, label, href) => {
    const h = safeHref(href.replace(/&amp;/g, '&'));
    if (!h) return label;
    const ext = /^https:/i.test(h) && !/^https:\/\/nyotly\.com/i.test(h);
    return `<a href="${escHtml(h)}"${ext ? ' rel="noopener" target="_blank"' : ''}>${label}</a>`;
  });
  t = t.replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>').replace(/(^|[^*])\*([^*\s][^*]*)\*/g, '$1<em>$2</em>');
  return t.replace(/\u0000(\d+)\u0000/g, (_, i) => `<code>${codes[i]}</code>`);
}

const BLOCKS = new Set(['answer', 'tip', 'note', 'caution', 'wording', 'faq', 'sources']);

/** @returns {{ html: string, toc: {id:string,text:string}[], faq: {q:string,a:string}[], links: string[], words: number, designs: string[] }} */
export function render(md) {
  const lines = String(md || '').replace(/\r\n?/g, '\n').split('\n');
  const out = [], toc = [], faq = [], links = [], designs = [], used = new Set();
  let words = 0, i = 0;
  const uid = text => { let id = slugify(text) || 'section', k = id, n = 2; while (used.has(k)) k = `${id}-${n++}`; used.add(k); return k; };
  const count = s => { words += (String(s).match(/[\p{L}\p{N}]+/gu) || []).length; };
  const collectLinks = s => { for (const m of String(s).matchAll(/\]\(([^)\s]+)\)/g)) links.push(m[1]); };

  function list(start) {                                       // consecutive list lines → <ul>/<ol>
    const ordered = /^\d+\.\s/.test(lines[start]);
    const items = []; let j = start, check = false;
    while (j < lines.length && (ordered ? /^\d+\.\s/ : /^[-*]\s/).test(lines[j])) {
      let t = lines[j].replace(/^(\d+\.|[-*])\s+/, '');
      const c = t.match(/^\[( |x)\]\s+/i); if (c) { check = true; t = t.slice(c[0].length); }
      count(t); collectLinks(t); items.push(inline(t)); j++;
    }
    const tag = ordered ? 'ol' : 'ul';
    out.push(`<${tag}${check ? ' class="jr-check"' : ''}>${items.map(x => `<li>${x}</li>`).join('')}</${tag}>`);
    return j;
  }
  function table(start) {
    const rows = []; let j = start;
    while (j < lines.length && /^\|.*\|\s*$/.test(lines[j])) { rows.push(lines[j].trim().slice(1, -1).split('|').map(c => c.trim())); j++; }
    const sep = rows[1] && rows[1].every(c => /^:?-{2,}:?$/.test(c));
    const head = sep ? rows[0] : null, body = sep ? rows.slice(2) : rows;
    rows.flat().forEach(c => { count(c); collectLinks(c); });
    out.push(`<div class="jr-table" role="region" aria-label="Table" tabindex="0"><table>${head ? `<thead><tr>${head.map(c => `<th scope="col">${inline(c)}</th>`).join('')}</tr></thead>` : ''}<tbody>${body.map(r => `<tr>${r.map((c, k) => k === 0 && head ? `<th scope="row">${inline(c)}</th>` : `<td>${inline(c)}</td>`).join('')}</tr>`).join('')}</tbody></table></div>`);
    return j;
  }
  function para(start) {
    const buf = []; let j = start;
    while (j < lines.length && lines[j].trim() && !/^(#{2,4}\s|[-*]\s|\d+\.\s|>\s?|\||:::|::designs|---\s*$)/.test(lines[j])) { buf.push(lines[j].trim()); j++; }
    const t = buf.join(' '); count(t); collectLinks(t); out.push(`<p>${inline(t)}</p>`); return j;
  }
  function block(kind, title, body) {
    if (kind === 'faq') {
      const qs = []; let cur = null;
      for (const l of body) { const q = l.match(/^Q:\s*(.+)/), a = l.match(/^A:\s*(.+)/);
        if (q) { cur = { q: q[1].trim(), a: '' }; qs.push(cur); } else if (a && cur) cur.a += (cur.a ? ' ' : '') + a[1].trim(); else if (cur && l.trim()) cur.a += ' ' + l.trim(); }
      qs.forEach(x => { faq.push(x); count(x.q + ' ' + x.a); collectLinks(x.a); });
      const id = uid('Common questions'); toc.push({ id, text: 'Common questions' });
      out.push(`<section class="jr-faq" aria-labelledby="${id}"><h2 id="${id}">Common questions</h2>${qs.map(x => `<details><summary>${inline(x.q)}</summary><p>${inline(x.a)}</p></details>`).join('')}</section>`);
      return;
    }
    if (kind === 'sources') {
      const items = body.filter(l => /^[-*]\s/.test(l)).map(l => { const t = l.replace(/^[-*]\s+/, ''); collectLinks(t); return `<li>${inline(t)}</li>`; });
      out.push(`<aside class="jr-sources" aria-label="Sources and references"><h2>Sources &amp; further reading</h2><ol>${items.join('')}</ol></aside>`);
      return;
    }
    const inner = render(body.join('\n'));
    words += inner.words; links.push(...inner.links);
    if (kind === 'answer') out.push(`<div class="jr-answer"><p class="jr-answer-k">The short answer</p>${inner.html}</div>`);
    else if (kind === 'wording') out.push(`<figure class="jr-wording${/[\u0900-\u0DFF]/.test(title || '') ? ' jr-indic' : ''}"><figcaption>${inline(title || 'Wording')}</figcaption><blockquote>${inner.html}</blockquote><button type="button" class="jr-copy" data-copy hidden>Copy</button></figure>`);
    else out.push(`<aside class="jr-${kind}"><p class="jr-side-k">${{ tip: 'Tip', note: 'Note', caution: 'Worth knowing' }[kind]}</p>${inner.html}</aside>`);
  }

  while (i < lines.length) {
    const l = lines[i];
    if (!l.trim()) { i++; continue; }
    let m;
    if ((m = l.match(/^(#{2,4})\s+(.+)/))) {
      const lv = Math.min(4, m[1].length), text = m[2].trim(), id = uid(text); count(text);
      if (lv === 2) toc.push({ id, text });
      out.push(`<h${lv} id="${id}">${inline(text)}</h${lv}>`); i++; continue;
    }
    if ((m = l.match(/^:::(\w+)\s*(.*)$/)) && BLOCKS.has(m[1])) {
      const body = []; i++;
      while (i < lines.length && !/^:::\s*$/.test(lines[i])) body.push(lines[i++]);
      i++; block(m[1], m[2].trim(), body); continue;
    }
    if ((m = l.match(/^::designs\s+([a-z-]+)/))) { designs.push(m[1]); out.push(`<div class="jr-designs" data-designs="${escHtml(m[1])}"></div>`); i++; continue; }
    if (/^---\s*$/.test(l)) { out.push('<hr>'); i++; continue; }
    if (/^>\s?/.test(l)) { const q = []; while (i < lines.length && /^>\s?/.test(lines[i])) q.push(lines[i++].replace(/^>\s?/, '')); const t = q.join(' '); count(t); out.push(`<blockquote><p>${inline(t)}</p></blockquote>`); continue; }
    if (/^([-*]|\d+\.)\s/.test(l)) { i = list(i); continue; }
    if (/^\|/.test(l)) { i = table(i); continue; }
    i = para(i);
  }
  return { html: out.join('\n'), toc, faq, links, words, designs };
}

export const readingMinutes = words => Math.max(1, Math.round(words / 200));
